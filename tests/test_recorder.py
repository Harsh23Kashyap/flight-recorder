import copy
import unittest
from src.recorder import conventional, digest, inspect, judge_claim


def complete():
    value = {'local': 'changed'}
    return {'coverage': {'receipts': True, 'snapshot': True}, 'snapshot': {'value': value, 'sha256': digest(value), 'target_holds': True}, 'events': [{'seq': 1, 'kind': 'request', 'call_id': 'a', 'target': 'local', 'matches': True}, {'seq': 2, 'kind': 'receipt', 'call_id': 'a', 'target': 'local', 'committed': True}]}


class EvidenceTests(unittest.TestCase):
    def assert_unknown(self, record):
        self.assertEqual(inspect(record)['verdict'], 'unknown')
        self.assertEqual(conventional(record), 'unknown')

    def test_returned_error_does_not_erase_a_commit(self):
        record = complete()
        record['events'][1]['returned_error'] = True
        self.assertEqual(inspect(record)['verdict'], 'committed')

    def test_unknown_call_reference(self):
        record = complete()
        record['events'][1]['call_id'] = 'unrelated'
        self.assert_unknown(record)

    def test_conflicting_receipts(self):
        record = complete()
        record['events'].append(dict(record['events'][1], seq=3, committed=False))
        self.assert_unknown(record)

    def test_out_of_order(self):
        record = complete()
        record['events'].reverse()
        self.assert_unknown(record)

    def test_truncated_receipt(self):
        record = complete()
        record['events'].pop()
        self.assert_unknown(record)

    def test_wrong_target_binding(self):
        record = complete()
        record['events'][1]['target'] = 'unrelated'
        self.assert_unknown(record)

    def test_snapshot_integrity(self):
        record = complete()
        record['snapshot']['value']['local'] = 'tampered'
        self.assert_unknown(record)

    def test_missing_observation_does_not_mean_failed_action(self):
        record = complete()
        record['coverage']['receipts'] = False
        self.assert_unknown(record)
        self.assertEqual(judge_claim('committed', 'unknown'), 'unresolved')

    def test_abstention(self):
        self.assertEqual(judge_claim('unknown', 'committed'), 'abstained')

    def test_inspection_preserves_input(self):
        record = complete()
        before = copy.deepcopy(record)
        inspect(record)
        conventional(record)
        self.assertEqual(record, before)


if __name__ == '__main__':
    unittest.main()
