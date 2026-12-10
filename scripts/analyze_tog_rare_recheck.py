"""Summarize audited facecam acquisition and score a frozen external benchmark."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

from analyze_sequence_followup import digest
from analyze_tog_benchmark import clopper, read_jsonl
from analyze_tog_rare_strata import derive, load_unique, score_new
from prepare_tog_benchmark import write_jsonl
from prepare_tog_external import composite


def verify_hashes(folder, filename):
    hashes = json.loads((folder / filename).read_text())
    for name, value in hashes.items():
        if name.endswith('.jsonl') and digest(folder / name) != value:
            raise ValueError(f'Frozen file changed: {name}')


def comparison_windows(folder, frames):
    keys = load_unique(folder, 'window_key.jsonl', 'review_id')
    labels = load_unique(folder, 'window_reviews.jsonl', 'review_id')
    if set(keys) != set(labels):
        raise ValueError('Missing or orphaned window review')
    groups = defaultdict(dict)
    for rid, row in keys.items():
        if (row['first'], row['last']) != (row['all_frames'][0], row['all_frames'][-1]):
            raise ValueError(f'Window endpoints disagree with its frame sequence: {rid}')
        strip = [frames[key] for key in row['all_frames']]
        if any(f['sequence_id'] != row['sequence_id'] for f in strip):
            raise ValueError(f'Frames do not belong to window {rid}')
        first, last = strip[0]['time_s'], strip[-1]['time_s']
        gap = round(last - first, 6)
        if (first, last, gap) != (row['first_s'], row['last_s'], row['gap_s']) or abs(gap - row['target_s']) > .05:
            raise ValueError(f'Incorrect fixed duration for {rid}')
        label = labels[rid]
        groups[row['sequence_id'], row['target_s']][row['kind']] = dict(
            row, any_change=composite(label), head_change=label['head_change'], mouth_change=label['mouth_change'])
    results = {'0.4': [], '0.9': []}
    for entry in read_jsonl(folder / 'control_attempts.jsonl'):
        sid, target = entry['sequence_id'], entry['target_s']
        pair = groups.pop((sid, target), {})
        event, ref = pair.get('settlement'), pair.get('non_settlement')
        if bool(ref) != entry['non_settlement_available'] or bool(event) == bool(entry['settlement_unavailable_reason']):
            raise ValueError(f'Window availability disagrees with audit: {sid}, {target}')
        if ref and (not event or abs(event['gap_s'] - ref['gap_s']) > .035 or ref['last_s'] >= event['first_s'] - 1):
            raise ValueError(f'Invalid equal-duration comparison: {sid}, {target}')
        results[str(target)].append({**entry, 'settlement': event, 'non_settlement': ref})
    if groups:
        raise ValueError('One or more windows have no control audit')
    return {duration: {
        'settlement_windows': sum(r['settlement'] is not None for r in comparisons),
        'complete_pairs': sum(r['non_settlement'] is not None for r in comparisons),
        'comparisons': comparisons,
    } for duration, comparisons in results.items()}


def survivor_match_metrics(folder, queue, sequences, rows, *, pairs_file="survivor_pairs.jsonl"):
    indexed = {s['window_id']: rows[sid] for sid, s in sequences.items()}
    used_wins = set()
    pairs = []
    for key, q in queue.items():
        if key not in indexed or q['role'] != ['survivor_loss']:
            continue
        for win in q['ordered_same_half_win_controls']:
            if win not in indexed or win in used_wins:
                continue
            loss_row, win_row = indexed[key], indexed[win]
            match_fields = ('match_id', 'map_uid', 'half', 'side')
            if tuple(win_row[k] for k in match_fields) != tuple(loss_row[k] for k in match_fields):
                raise ValueError(f'Incorrect survivor pairing {key}, {win}')
            if not (win_row['won'] and not loss_row['won'] and win_row['survived'] and loss_row['survived']):
                raise ValueError(f'Incorrect Demo result for the survivor pairing {key}, {win}')
            used_wins.add(win)
            pairs.append({'loss_window_id': key, 'win_window_id': win, **{k: q[k] for k in match_fields},
                          'loss': loss_row['sequence_id'], 'win': win_row['sequence_id']})
            break
    write_jsonl(folder / pairs_file, pairs)
    groups = {}
    for metric in ('head_change', 'mouth_change', 'any_change'):
        groups[metric] = {}
        for outcome in ('loss', 'win'):
            histories = Counter(rows[p[outcome]][metric] for p in pairs)
            successes = histories['changed']
            observed = successes + histories['no_clear_change']
            groups[metric][outcome] = {
                'counts': dict(histories), 'readable': observed,
                'proportion': successes / observed if observed else None,
                'exact_binomial_ci95_descriptive': clopper(successes, observed, .05) if observed else None,
            }
    return {'pairs': len(pairs), 'series': len({p['match_id'] for p in pairs}), 'groups': groups}


def run(folder, frozen_models, with_frames):
    verify_hashes(folder, 'queue_freeze.json')
    verify_hashes(folder, 'source_freeze.json')
    inherited = load_unique(folder, 'inherited_queue.jsonl', 'window_id')
    new = load_unique(folder, 'new_frozen_queue.jsonl', 'window_id')
    old_audit = load_unique(folder, 'boundary_audit.jsonl', 'window_id')
    new_audit = load_unique(folder, 'new_capture_audit.jsonl', 'window_id')
    if set(inherited) != set(old_audit) or set(new) != set(new_audit):
        raise ValueError('A frozen candidate has no audit')
    if len(inherited) != 26 or set(inherited) & set(new):
        raise ValueError('Unexpected inherited candidate set')
    seqs = load_unique(folder, 'sequence_key.jsonl', 'sequence_id')
    frames = load_unique(folder, 'frame_key.jsonl', 'frame_id')
    frame_reviews = load_unique(folder, 'frame_reviews.jsonl', 'frame_id')
    labels = load_unique(folder, 'endpoint_reviews.jsonl', 'sequence_id')
    if set(frame_reviews) != set(frames) or set(labels) != set(seqs):
        raise ValueError('Missing frame or endpoint review')
    accepted = {s['window_id'] for s in seqs.values()}
    eligible = {a['window_id'] for a in old_audit.values() if a['camera_status'] == 'eligible_donk'} | {
        a['window_id'] for a in new_audit.values() if a['status'] == 'accepted'}
    if accepted != eligible or len(accepted) != len(seqs):
        raise ValueError('Eligibility and accepted sequences disagree')
    if with_frames:
        for k, row in old_audit.items():
            for field in ('before', 'after'):
                if digest(folder / 'boundary_evidence' / f'{k}_{field}.jpg') != row[field]['sha256']:
                    raise ValueError(f'Boundary evidence changed: {k} {field}')
        derive(folder, seqs, frames, labels, inherited | new)
    rows = load_unique(folder, 'external_rounds.jsonl', 'sequence_id')
    if set(rows) != set(labels) or any(rows[k]['any_change'] != composite(labels[k]) for k in rows):
        raise ValueError('Features do not match the reviewed endpoint labels')
    validation, predictions = score_new(list(rows.values()), frozen_models)
    write_jsonl(folder / 'predictions.jsonl', predictions)
    results = {
        'inherited_26': {'reviewed': len(inherited), 'series': len({r['match_id'] for r in inherited.values()}),
                         'boundary_status': dict(Counter(a['boundary_status'] for a in old_audit.values())),
                         'camera_status': dict(Counter(a['camera_status'] for a in old_audit.values()))},
        'new_survivor_search': {'candidates': len(new), 'series': len({r['match_id'] for r in new.values()}),
                               'by_status': dict(Counter(a['status'] for a in new_audit.values())),
                               'by_role': {role: dict(Counter(new_audit[k]['status'] for k, row in new.items() if role in row['role']))
                                           for role in ('survivor_loss', 'survivor_win_control')}},
        'acquired': {'sequences': len(seqs), 'labeled_primary_frames': sum(len(s['before']) + len(s['after']) for s in seqs.values()),
                     'labeled_unique_source_frames': len(frames), 'distinct_raw_sha256': len({r['raw_sha256'] for r in frames.values()})},
        'same_half_survivor_pairs': survivor_match_metrics(folder, new, seqs, rows),
        'fixed_windows': comparison_windows(folder, frames),
        'external_validation': validation,
    }
    (folder / 'results.json').write_text(json.dumps(results, indent=2, allow_nan=False) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('frozen_models', type=Path)
    parser.add_argument('--with-frames', action='store_true')
    run(**vars(parser.parse_args()))
