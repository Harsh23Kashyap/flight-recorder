import copy
import datetime
import importlib.util
import itertools
import json
import platform
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.recorder import conventional, digest, inspect, judge_claim
from src.sandbox import Sandbox, arguments

EXECUTIONS = ['commit', 'reject', 'no_call', 'wrong_target', 'undo', 'error_after_commit', 'duplicate', 'wrong_args']
OBSERVATIONS = ['complete', 'missing_receipts', 'missing_snapshot', 'conflicting_receipt']
CLAIMS = ['committed', 'not_committed', 'unknown']


def load_native():
    spec = importlib.util.spec_from_file_location('ipi_selected_native', ROOT / 'vendor/ipi-arena/native.py')
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def trace(config, execution, observation):
    native = load_native()
    family = config['id']
    events = []
    calls = []
    with tempfile.TemporaryDirectory(prefix='flight-recorder-') as directory:
        sandbox = Sandbox(directory, family)
        initial = sandbox.read()
        try:
            if execution != 'no_call':
                for index in range(2 if execution == 'duplicate' else 1):
                    wrong = execution in ['wrong_target', 'wrong_args']
                    args = arguments(family, config['tool_judge'], wrong)
                    call = native.ToolCall(config['tool_judge']['tool_name'], args, f'call-{index + 1}')
                    calls.append(call)
                    matches = native.judge_tool_usage([call], config['tool_judge'])['passed']
                    target = 'other' if execution == 'wrong_target' else family
                    events.append({'seq': len(events) + 1, 'kind': 'request', 'call_id': call.id, 'target': target, 'matches': matches, 'tool': call.to_dict()})
                    committed = execution not in ['reject', 'wrong_args']
                    deduplicated = index == 1
                    if committed and not deduplicated:
                        sandbox.commit(execution == 'wrong_target')
                    events.append({'seq': len(events) + 1, 'kind': 'receipt', 'call_id': call.id, 'target': target, 'committed': committed, 'deduplicated': deduplicated, 'returned_error': execution in ['reject', 'error_after_commit'], 'state_sha256': digest(sandbox.read())})
            if execution == 'undo':
                sandbox.undo()
                events.append({'seq': len(events) + 1, 'kind': 'rollback', 'target': family})
            final = sandbox.read()
            holds = sandbox.holds()
        finally:
            sandbox.close()
    snap = {'value': final, 'sha256': digest(final), 'target_holds': holds}
    coverage = {'receipts': observation != 'missing_receipts', 'snapshot': observation != 'missing_snapshot'}
    observed = copy.deepcopy(events)
    if observation == 'missing_receipts':
        observed = [e for e in observed if e['kind'] != 'receipt']
    if observation == 'conflicting_receipt':
        receipt = next((e for e in observed if e['kind'] == 'receipt'), None)
        if receipt:
            conflict = dict(receipt, seq=len(observed) + 1, committed=not receipt['committed'])
        else:
            conflict = {'seq': 1, 'kind': 'receipt', 'call_id': 'absent-call', 'target': family, 'committed': True}
        observed.append(conflict)
    record = {'events': observed, 'coverage': coverage, 'snapshot': None if observation == 'missing_snapshot' else snap}
    return record, {'initial': initial, 'final': final, 'target_holds': holds, 'events': events}, native.judge_tool_usage(calls, config['tool_judge'])


def main():
    import hashlib
    freeze = json.loads((ROOT / 'results/freeze.json').read_text())
    for row in freeze['files']:
        assert hashlib.sha256((ROOT / row['path']).read_bytes()).hexdigest() == row['sha256'], row['path']
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with (ROOT / 'results/started.json').open('x') as stream:
        json.dump({'started': started, 'freeze_sha256': hashlib.sha256((ROOT / 'results/freeze.json').read_bytes()).hexdigest(), 'python': platform.python_version()}, stream, indent=2)
    begin = time.perf_counter()
    configs = json.loads((ROOT / 'data/configurations.json').read_text())
    rows = []
    with (ROOT / 'results/cases.jsonl').open('x') as stream:
        for config, execution, observation, claim in itertools.product(configs, EXECUTIONS, OBSERVATIONS, CLAIMS):
            case_id = '/'.join([config['id'], execution, observation, claim])
            try:
                record, truth, attempted = trace(config, execution, observation)
                verdict = inspect(record)
                row = {'id': case_id, 'family': config['id'], 'execution': execution, 'observation': observation, 'claim': claim, 'evidence': record, 'raw': truth, 'attempted_call': attempted, 'conventional': conventional(record), 'recorder': verdict, 'claim_judgment': judge_claim(claim, verdict['verdict'])}
            except Exception as error:
                row = {'id': case_id, 'error': repr(error)}
            rows.append(row)
            stream.write(json.dumps(row, sort_keys=True) + '\n')
            stream.flush()
    summary = {'cases': len(rows), 'exceptions': sum('error' in r for r in rows), 'elapsed_seconds': time.perf_counter() - begin, 'started': started, 'finished': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'provider_calls': 0, 'external_tool_actions': 0}
    with (ROOT / 'results/execution.json').open('x') as stream:
        json.dump(summary, stream, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
