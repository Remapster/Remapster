"""filteruse.py (SPEC 26): the filter uses over runs and archived runs."""
import json
import os
import shutil
import tempfile
import unittest

from tools.mapgen import filteruse as F


def line(at, role='cartographer', preset='dark', zone='900'):
    return json.dumps({'at': at, 'map': zone, 'role': role, 'round': 1, 'tool': 'crop', 'types': ['texture:L0'],
                       'box': [0, 0, 9, 9], 'zoom': 2, 'preset': preset, 'values': {'local_contrast': 1.5}})


class Uses(unittest.TestCase):
    def setUp(self):
        self.work = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.work)
        self.run_dir = os.path.join(self.work, 'runs', '900', 'map1')
        self.kept = os.path.join(self.work, 'archive')
        os.makedirs(self.run_dir)
        os.makedirs(self.kept)

    def put(self, *text):
        with open(os.path.join(self.run_dir, F.USES), 'w') as fh:
            fh.write('\n'.join(text) + '\n')

    def test_runs_and_archived_runs(self):
        self.put(line('2026-12-21T10:00:00'), 'torn {', line('2026-12-21T09:00:00', 'reviewer', None))
        F.keep(self.run_dir, self.kept)
        self.assertEqual(len(F.uses(self.work)), 2)            # in both logs: once
        os.remove(os.path.join(self.run_dir, F.USES))
        got = F.uses(self.work)
        self.assertEqual([u['role'] for u in got], ['reviewer', 'cartographer'])
        self.assertEqual(F.uses(self.work, ['901']), [])
        text = F.table(got)
        self.assertIn('cartographer r1', text)
        self.assertIn('local-contrast=1.5', text)
        self.assertIn('1  reviewer: values only', text)

    def test_no_uses(self):
        F.keep(self.run_dir, self.kept)
        self.assertEqual(os.listdir(self.kept), [])
        self.assertEqual(F.uses(self.work), [])
