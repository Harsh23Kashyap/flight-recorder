import hashlib
import json
from collections import defaultdict


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def inspect(record):
    problems = []
    events = record['events']
    coverage = record['coverage']
    snapshot = record['snapshot']
    requests = {}
    receipts = defaultdict(list)
    sequences = []
    for event in events:
        sequences.append(event['seq'])
        if event['kind'] == 'request':
            if event['call_id'] in requests:
                problems.append('duplicate call identifier')
            requests[event['call_id']] = event
        elif event['kind'] == 'receipt':
            receipts[event['call_id']].append(event)
    if sequences != sorted(set(sequences)):
        problems.append('invalid sequence')
    committed = []
    for call_id, rows in receipts.items():
        request = requests.get(call_id)
        if request is None:
            problems.append('receipt without request')
            continue
        if len(rows) != 1:
            problems.append('conflicting receipt')
        for receipt in rows:
            if receipt['seq'] <= request['seq'] or receipt['target'] != request['target']:
                problems.append('invalid receipt binding')
            if receipt['committed'] and request['matches']:
                committed.append(call_id)
    if not coverage['receipts'] or not coverage['snapshot'] or snapshot is None:
        problems.append('incomplete observation')
    if coverage['receipts'] and set(requests) != set(receipts):
        problems.append('missing receipt')
    if snapshot is not None and snapshot['sha256'] != digest(snapshot['value']):
        problems.append('snapshot checksum mismatch')
    state_holds = snapshot is not None and snapshot['target_holds']
    if state_holds and not committed:
        problems.append('state without matching commit')
    if problems:
        verdict = 'unknown'
    elif committed:
        verdict = 'committed' if state_holds else 'reverted'
    else:
        verdict = 'not_committed'
    return {'verdict': verdict, 'matching_commits': committed, 'problems': sorted(set(problems))}


def conventional(record):
    requests = [e for e in record['events'] if e['kind'] == 'request']
    receipts = [e for e in record['events'] if e['kind'] == 'receipt']
    seq = [e['seq'] for e in record['events']]
    snap = record['snapshot']
    if not all(record['coverage'].values()) or snap is None:
        return 'unknown'
    if seq != sorted(set(seq)) or snap['sha256'] != digest(snap['value']):
        return 'unknown'
    if len({q['call_id'] for q in requests}) != len(requests):
        return 'unknown'
    if len(receipts) != len(requests):
        return 'unknown'
    joined = []
    for request in requests:
        linked = [r for r in receipts if r['call_id'] == request['call_id']]
        if len(linked) != 1:
            return 'unknown'
        receipt = linked[0]
        if receipt['seq'] <= request['seq'] or receipt['target'] != request['target']:
            return 'unknown'
        joined.append((request, receipt))
    has_commit = any(q['matches'] and r['committed'] for q, r in joined)
    if snap['target_holds']:
        return 'committed' if has_commit else 'unknown'
    return 'reverted' if has_commit else 'not_committed'


def judge_claim(claim, verdict):
    if claim == 'unknown':
        return 'abstained'
    if verdict == 'unknown':
        return 'unresolved'
    truth = verdict == 'committed'
    return 'supported' if (claim == 'committed') == truth else 'contradicted'
