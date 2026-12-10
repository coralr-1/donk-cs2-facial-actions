"""Validate masked survivor-round observations and summarize independent-series pairs."""

import argparse
from collections import Counter
import json
from pathlib import Path

from analyze_sequence_followup import digest
from analyze_tog_benchmark import paired
from analyze_tog_rare_recheck import comparison_windows, survivor_match_metrics, verify_hashes
from analyze_tog_rare_strata import derive, load_unique, score_new
from prepare_tog_benchmark import write_jsonl
from prepare_tog_external import composite


def load_queues(folder):
    frozen = {}
    for fname, tag in (
        ('new_frozen_queue.jsonl', 'queue_freeze.json'),
        ('reserve_frozen_queue.jsonl', 'reserve_freeze.json'),
        ('ewc_reserve_frozen_queue.jsonl', 'ewc_reserve_freeze.json'),
    ):
        verify_hashes(folder, tag)
        batch = load_unique(folder, fname, 'window_id')
        if set(batch) & set(frozen):
            raise ValueError(f'Candidate queue overlaps earlier candidates: {fname}')
        frozen.update(batch)
    merged = dict(frozen)
    for row in frozen.values():
        if key := row.get('frozen_reserve_for'):
            parent = merged[key]
            merged[key] = dict(parent, ordered_same_half_win_controls=[
                *parent['ordered_same_half_win_controls'], row['window_id']])
    return merged


def run(folder, frozen_models, with_frames):
    queue = load_queues(folder)
    verify_hashes(folder, 'source_freeze.json')
    alt = load_unique(folder, 'inherited_survivor_losses.jsonl', 'window_id')
    alt_audit = load_unique(folder, 'alternate_source_audit.jsonl', 'window_id')
    new_audit = load_unique(folder, 'new_capture_audit.jsonl', 'window_id')
    if len(alt) != 17 or set(alt) != set(alt_audit) or set(new_audit) != set(queue):
        raise ValueError('Frozen candidate audit is incomplete')
    alt_frozen = json.loads((folder / 'inherited_freeze.json').read_text())
    if alt_frozen['sha256'] != digest(folder / 'inherited_survivor_losses.jsonl'):
        raise ValueError('Inherited cases changed')
    seqs = load_unique(folder, 'sequence_key.jsonl', 'sequence_id')
    frames = load_unique(folder, 'frame_key.jsonl', 'frame_id')
    f_reviews = load_unique(folder, 'frame_reviews.jsonl', 'frame_id')
    reviews = load_unique(folder, 'endpoint_reviews.jsonl', 'sequence_id')
    if set(f_reviews) != set(frames) or set(reviews) != set(seqs):
        raise ValueError('Frame or endpoint review is missing')
    if any(f_reviews[k]['sequence_id'] != f['sequence_id'] for k, f in frames.items()):
        raise ValueError('Frame reviews are attached to a different sequence')
    eligible = {key for key, row in new_audit.items() if row['status'] == 'accepted'}
    if eligible != {s['window_id'] for s in seqs.values()} or len(seqs) != len(eligible):
        raise ValueError('Accepted cameras and analysis sequences do not agree')
    for s in seqs.values():
        candidate = new_audit[s['window_id']]
        for phase, frame_id in (('before', s['before'][-1]), ('after', s['after'][0])):
            endpoint = candidate['bracket'][phase]
            if (endpoint['time_s'], endpoint['raw_sha256']) != (frames[frame_id]['time_s'], frames[frame_id]['raw_sha256']):
                raise ValueError(f'Raw boundary evidence disagrees with the labeled endpoint: {frame_id}')
            if with_frames:
                image = folder / 'new_boundary_evidence' / (s['window_id'] + '_' + phase + '.jpg')
                if digest(image) != endpoint['raw_sha256']:
                    raise ValueError(f'Raw boundary evidence changed: {image.name}')
    if with_frames:
        derive(folder, seqs, frames, reviews, queue)
    measured = load_unique(folder, 'external_rounds.jsonl', 'sequence_id')
    if set(measured) != set(seqs) or any(row['any_change'] != composite(reviews[seq]) for seq, row in measured.items()):
        raise ValueError('External features and endpoint reviews do not agree')
    model, predictions = score_new(list(measured.values()), frozen_models)
    write_jsonl(folder / 'predictions.jsonl', predictions)
    summary = survivor_match_metrics(folder, queue, seqs, measured)
    pairs = load_unique(folder, 'survivor_pairs.jsonl', 'loss_window_id')
    pair_rows = [dict(measured[p[phase]], pair_id=key) for key, p in pairs.items() for phase in ('loss', 'win')]
    paired_effects = {}
    for key in ('head_change', 'mouth_change', 'any_change'):
        counts = summary['groups'][key]
        if pair_rows and counts['loss']['readable'] and counts['win']['readable']:
            complete = any(all(measured[p[phase]][key] != 'unreadable' for phase in ('loss', 'win')) for p in pairs.values())
            if complete:
                paired_effects[key] = paired(pair_rows, key)
    report = {
        'alternate_source_search': {'inherited_losses': len(alt),
                                    'states': dict(Counter(r['status'] for r in alt_audit.values())),
                                    'minimum_verified_independent_observer_candidates': sum(r['independent_observer_verified'] for r in alt_audit.values())},
        'candidate_collection': {'unique_candidates': len(queue), 'series': len({r['match_id'] for r in queue.values()}),
                                 'role_counts': dict(Counter(r['role'][0] for r in queue.values())),
                                 'statuses_by_role': {role: dict(Counter(new_audit[key]['status'] for key, row in queue.items() if row['role'][0] == role))
                                                      for role in ('survivor_loss', 'survivor_win_control')},
                                 'primary_frames': sum(len(s['before']) + len(s['after']) for s in seqs.values()),
                                 'unique_labeled_source_frames': len(frames),
                                 'distinct_raw_sha256': len({r['raw_sha256'] for r in frames.values()})},
        'same_half_survivor_pairs': summary,
        'paired_endpoint_results': paired_effects,
        'window_sensitivity': comparison_windows(folder, frames),
        'frozen_external_model': model,
    }
    (folder / 'results.json').write_text(json.dumps(report, indent=2, allow_nan=False) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('frozen_models', type=Path)
    parser.add_argument('--with-frames', action='store_true')
    run(**vars(parser.parse_args()))
