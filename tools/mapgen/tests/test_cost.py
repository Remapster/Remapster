"""What a session without claude's result cost, from its transcript (cost.py)."""
import json
import os
import tempfile
import unittest

from tools.mapgen import cost


def call(id_, at='2026-12-22T09:48:15.682Z', model='claude-opus-5-6', **usage):
    return {'type': 'assistant', 'timestamp': at, 'message': {'id': id_, 'model': model, 'usage': usage}}


class CostTests(unittest.TestCase):
    # the retry of 173/1's surveyor, for which claude itself said 0.5762268 USD
    REAL = dict(input_tokens=22, output_tokens=6627, cache_read_input_tokens=504914, cache_creation_input_tokens=42827,
                cache_creation={'ephemeral_1h_input_tokens': 42827, 'ephemeral_5m_input_tokens': 0},
                speed='standard', service_tier='standard', inference_geo='global', server_tool_use={'web_search_requests': 0})

    def of(self, *rows, since=0, tail=''):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 's.jsonl')
            with open(p, 'w') as fh:
                fh.write('\n'.join(json.dumps(r) for r in rows) + '\n' + tail)
            return cost.of_transcript(p, since)

    def test_as_claude_counts(self):
        tokens, usd = self.of(call('a', **self.REAL))
        self.assertAlmostEqual(usd, 0.5762268, places=5)
        self.assertEqual(tokens['cache_read_input_tokens'], 504914)

    def test_a_call_counts_once_and_only_since_the_try_began(self):
        rows = [call('old', '2026-12-22T09:00:00Z', output_tokens=1000), call('a', output_tokens=1), call('a', output_tokens=100),
                {'type': 'user', 'message': {'content': 'x'}}, call('s', model='<synthetic>', output_tokens=9)]
        tokens, usd = self.of(*rows, since=1797932000, tail='{"type": "assis')       # cut off in the middle of a line
        self.assertEqual((tokens['output_tokens'], usd), (100, 0.002))

    def test_no_dollars_where_the_price_is_not_sure(self):
        for kw in ({'model': 'claude-later-9'}, {'speed': 'fast'}, {'inference_geo': 'us'}, {'service_tier': 'priority'},
                   {'cache_creation_input_tokens': 5}, {'server_tool_use': {'web_search_requests': 1}}):
            tokens, usd = self.of(call('a', output_tokens=100), call('b', **{'output_tokens': 10, **kw}))
            self.assertEqual((tokens['output_tokens'], usd), (110, None), kw)

    def test_nothing_to_count(self):
        self.assertEqual(self.of({'type': 'user'}), ({}, None))
        self.assertEqual(cost.of_transcript(None, 0), ({}, None))
        self.assertEqual(cost.of_transcript('/nowhere.jsonl', 0), ({}, None))
