"""Audit matched survivor rounds and test preregistered camera readability."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

from analyze_sequence_followup import digest
from analyze_tog_benchmark import clopper
from analyze_tog_rare_recheck import comparison_windows, survivor_match_metrics, verify_hashes
from analyze_tog_rare_strata import derive, load_unique, score_new
from prepare_tog_benchmark import write_jsonl
from prepare_tog_external import composite


def frozen_queue(folder, filename, manifest):
    verify_hashes(folder, manifest)
    return load_unique(folder, filename, 'window_id')


def run(folder, frozen_models, with_frames):
    first = frozen_queue(folder, 'new_frozen_queue.jsonl', 'queue_freeze.json')
    extra = frozen_queue(folder, 'supplement_frozen_queue.jsonl', 'supplement_freeze.json')
    reserve = frozen_queue(folder, 'esl_reserve_frozen_queue.jsonl', 'esl_reserve_freeze.json')
    eternal = frozen_queue(folder, 'eternal_fire_frozen_queue.jsonl', 'eternal_fire_freeze.json')
    queue = first | extra | reserve
    if len(queue | eternal) != len(first) + len(extra) + len(reserve) + len(eternal):
        raise ValueError('Frozen lists overlap')
    for key, row in reserve.items():
        parent = row['frozen_reserve_for']
        if parent not in extra:
            raise ValueError(f'No frozen loss for reserve control {key}')
        controls = [*queue[parent]['ordered_same_half_win_controls'], key]
        queue[parent] = dict(queue[parent], ordered_same_half_win_controls=controls)
    audit = load_unique(folder, 'new_capture_audit.jsonl', 'window_id')
    eternal_audit = load_unique(folder, 'eternal_fire_source_audit.jsonl', 'window_id')
    if set(audit) != set(queue) or set(eternal_audit) != set(eternal):
        raise ValueError('Candidate audit is incomplete')
    verify_hashes(folder, 'source_freeze.json')
    seqs = load_unique(folder, 'sequence_key.jsonl', 'sequence_id')
    frames = load_unique(folder, 'frame_key.jsonl', 'frame_id')
    frame_reviews = load_unique(folder, 'frame_reviews.jsonl', 'frame_id')
    reviews = load_unique(folder, 'endpoint_reviews.jsonl', 'sequence_id')
    if set(frame_reviews) != set(frames) or set(reviews) != set(seqs):
        raise ValueError('Missing frame or endpoint review')
    if any(frame_reviews[k]['sequence_id'] != f['sequence_id'] for k, f in frames.items()):
        raise ValueError('Frame review belongs to a different sequence')
    accepted = {k for k, row in (audit | eternal_audit).items() if row['status'] == 'accepted'}
    if accepted != {s['window_id'] for s in seqs.values()} or len(seqs) != len(accepted):
        raise ValueError('Accepted cameras and analysis sequences do not agree')
    for s in seqs.values():
        source = (audit | eternal_audit)[s['window_id']]
        for phase, frame_id in (('before', s['before'][-1]), ('after', s['after'][0])):
            endpoint = source['bracket'][phase]
            if (endpoint['time_s'], endpoint['raw_sha256']) != (
                frames[frame_id]['time_s'], frames[frame_id]['raw_sha256']
            ):
                raise ValueError(f'Raw and labeled endpoint evidence differ: {frame_id}')
            if with_frames:
                raw = folder / 'new_boundary_evidence' / (s['window_id'] + '_' + phase + '.jpg')
                if digest(raw) != endpoint['raw_sha256']:
                    raise ValueError(f'Raw boundary evidence changed: {raw.name}')
    if with_frames:
        derive(folder, seqs, frames, reviews, queue | eternal)
    readouts = load_unique(folder, 'external_rounds.jsonl', 'sequence_id')
    if set(readouts) != set(seqs) or any(row['any_change'] != composite(reviews[k]) for k, row in readouts.items()):
        raise ValueError('External features and endpoint reviews do not agree')
    new_readouts = {k: row for k, row in readouts.items() if seqs[k]['window_id'] in queue}
    new_sequences = {k: seqs[k] for k in new_readouts}
    all_pairs = survivor_match_metrics(folder, queue, new_sequences, new_readouts)
    pairs = load_unique(folder, 'survivor_pairs.jsonl', 'loss_window_id')
    strict_sequences = {
        sid for sid, row in new_readouts.items()
        if 'unreadable' not in (row['head_change'], row['mouth_change'])
        and all('unreadable' not in (frame_reviews[k]['head_pose'], frame_reviews[k]['mouth_state'])
                for phase in ('before', 'after') for k in seqs[sid][phase])
    }
    # Apply all-frame readability before pairing, so an unreadable earlier control
    # cannot displace a later fully readable candidate in the frozen ordering.
    strict = survivor_match_metrics(
        folder, queue, {sid: seqs[sid] for sid in strict_sequences}, new_readouts,
        pairs_file='strict_survivor_pairs.jsonl',
    )
    complete = load_unique(folder, 'strict_survivor_pairs.jsonl', 'loss_window_id')
    model, predictions = score_new(
        [new_readouts[sid] for pair in complete.values() for sid in (pair['loss'], pair['win'])], frozen_models
    )
    write_jsonl(folder / 'predictions.jsonl', predictions)
    paired_descriptive = {}
    for endpoint in ('head_change', 'mouth_change', 'any_change'):
        by_series = defaultdict(list)
        for pair in pairs.values():
            loss, win = (new_readouts[pair[side]][endpoint] for side in ('loss', 'win'))
            if 'unreadable' not in (loss, win):
                by_series[pair['match_id']].append((loss == 'changed', win == 'changed'))
        if not by_series:
            continue
        n = len(by_series)
        summary = {'readable_pairs': sum(map(len, by_series.values())), 'independent_series': n}
        for outcome, idx in (('loss', 0), ('win', 1)):
            positive_series = sum(any(pair[idx] for pair in group) for group in by_series.values())
            summary[outcome] = {
                'changed_rounds': sum(pair[idx] for group in by_series.values() for pair in group),
                'series_with_at_least_one_change': positive_series,
                'series_any_change_exact_ci95': clopper(positive_series, n, .05),
            }
        summary['equal_series_weighted_paired_difference'] = sum(
            sum(a - b for a, b in group) / len(group) for group in by_series.values()
        ) / n
        paired_descriptive[endpoint] = summary
    report = {
        'eternal_fire_nuke_r4': {
            'eligible_demo_win_candidates': len(eternal),
            'statuses': dict(Counter(row['status'] for row in eternal_audit.values())),
        },
        'candidate_collection': {
            'unique_candidates': len(queue),
            'series': len({r['match_id'] for r in queue.values()}),
            'statuses_by_role': {
                role: dict(Counter(audit[key]['status'] for key, row in queue.items() if role in row['role']))
                for role in ('survivor_loss', 'survivor_win_control')
            },
            'accepted_rounds': len(seqs),
            'primary_frames': sum(len(s['before']) + len(s['after']) for s in seqs.values()),
            'unique_labeled_source_frames': len(frames),
            'distinct_raw_sha256': len({r['raw_sha256'] for r in frames.values()}),
            'fully_readable_new_rounds': len(strict_sequences),
        },
        'survivor_pairs': all_pairs,
        'strict_survivor_pairs': strict,
        'exploratory_paired_endpoint_results': paired_descriptive,
        'window_sensitivity': comparison_windows(folder, frames),
        'strict_external_model': model,
    }
    (folder / 'results.json').write_text(json.dumps(report, indent=2, allow_nan=False) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('frozen_models', type=Path)
    parser.add_argument('--with-frames', action='store_true')
    run(**vars(parser.parse_args()))
