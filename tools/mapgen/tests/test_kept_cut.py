"""extract.kept_cut: a layer's cut kept in the map's cache. An old cut is never shown as the current one, a damaged file
is made again, and views at once leave no broken file; losing the cache costs time, nothing else."""
import functools
import glob
import os
import shutil
import tempfile
import threading
import unittest
from unittest import mock

import numpy as np

from tools.mapgen import extract as X, osys
from tools.mapgen.tests import soup
from tools.mapgen.tests.test_extract import scene
from tools.mapgen.tests.test_notfloor import write_notes
from tools.mapgen.tests.test_texture import quad


def street(bridge=6.0):
    """A street with a bridge over it (v 490..494) and a room (sub-area 7) beside it."""
    s = soup.Soup().floor(10, 0, 20, 40, 0)
    s.floor(0, 18, 10, 22, 0, h1=bridge).floor(10, 18, 20, 22, bridge).floor(20, 18, 30, 22, bridge, h1=0)
    return s.floor(-2, 16, 0, 24, 0).floor(30, 16, 32, 24, 0).floor(20, 0, 30, 10, 0, source=7)


BOXES = [soup.box('e', 15, 5, 1), soup.box('e', 1, 20, 1, bid='e1'), soup.box('m', 25, 5, 1.5, 6, 3, 4, param=7, bid='m0')]
CUT = {'op': 'cut', 'above': 2.0, 'why': 'roofs'}
BRIDGE = [9, 489, 21, 495]
small = functools.partial(X.cut_raster, g=512)          # a quarter of a view's grid: quicker


def trim_of(*ops, target=({},), **layer):
    return {'format': 'remapster-trim/2', 'trims': [
        {'name': 'L0', 'why': 'all', 'target': list(target), 'ops': [CUT, *ops], **layer}]}


@unittest.skipUnless(soup.HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
class KeptCutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.made = tempfile.TemporaryDirectory()
        soup.run(cls.made.name, street(), BOXES, stages=('bake', 'reach'))

    @classmethod
    def tearDownClass(cls):
        cls.made.cleanup()

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = os.path.join(self.tmp.name, 'repo')
        shutil.copytree(self.made.name, root)
        self.b = X.Bundle('900', repo=root)

    def cut(self, trim, new):
        """The kept cut of the trim's first layer: the one worked out from today's floor, and made again or not."""
        with mock.patch.object(X, 'cut_raster', side_effect=small) as made:
            got = X.kept_cut(self.b, trim, trim['trims'][0])
        self.assertEqual(made.call_count, int(new))
        want = small(trim['trims'][0], X.floor_spans(self.b, trim), self.b.frame())
        np.testing.assert_array_equal(got, want)
        self.assertEqual(got.dtype, want.dtype)
        return got

    def files(self):
        return sorted(glob.glob(self.b.path('geometry', 'cuts', '*')))

    def test_kept(self):
        a = self.cut(trim_of(), True)
        self.assertGreater(np.ptp(a), 5)                              # the bridge's floor is in it
        with mock.patch.object(X, 'floor_spans', side_effect=AssertionError('read the spans')):
            X.kept_cut(self.b, trim_of(), trim_of()['trims'][0])
        self.assertIsNone(X.kept_cut(self.b, trim_of(), {'name': 'L0', 'target': [{}], 'ops': []}))
        # a drop or a keep takes triangles, not floor: the cut stays, and is still the right one
        for op in ({'op': 'drop', 'ids': ['0:1'], 'why': 'x'}, {'op': 'keep', 'box': BRIDGE, 'why': 'x'}):
            self.cut(trim_of(op), False)
        self.assertEqual(len(self.files()), 1)

    def test_the_layers_floor_and_cuts(self):
        a = self.cut(trim_of(), True)
        for trim in (trim_of(target=[{'h': [-1, 1]}]), trim_of(exclude=[{'h': [5, 7]}]),
                     trim_of({'op': 'cut', 'h': 1.0, 'box': BRIDGE, 'why': 'x'}),
                     trim_of({'op': 'scenery', 'box': BRIDGE, 'h': [5, 7], 'why': 'a boat'})):
            self.assertFalse(np.array_equal(self.cut(trim, True), a))
            self.cut(trim, False)
        lower = trim_of()
        lower['trims'][0]['ops'] = [{**CUT, 'above': 1.5}]
        self.assertFalse(np.array_equal(self.cut(lower, True), a))

    def test_floor_marked_as_none(self):
        """A notfloor op, in this layer or another, and the editors' exclude remarks: added, changed and taken back."""
        a = self.cut(trim_of(), True)
        op = {'op': 'notfloor', 'box': BRIDGE, 'h': [5, 7], 'why': 'a beam'}
        b = self.cut(trim_of(op), True)
        self.assertFalse(np.array_equal(a, b))
        other = trim_of()
        other['trims'].append({'name': 'L1', 'why': 'x', 'target': [{}], 'ops': [op]})
        np.testing.assert_array_equal(self.cut(other, False), b)      # the same floor is marked
        write_notes(self.b, 'cartographer')
        self.cut(trim_of(), False)
        note = {'id': 'beam', 'kind': 'exclude', 'text': 'a beam', 'applies_to': {'box': BRIDGE, 'h': [5, 7]}}
        write_notes(self.b, 'cartographer', note)
        np.testing.assert_array_equal(self.cut(trim_of(), False), b)  # as the op above
        write_notes(self.b, 'cartographer', {**note, 'applies_to': {'box': [9, 489, 15, 495], 'h': [5, 7]}})
        c = self.cut(trim_of(), True)
        self.assertFalse(np.array_equal(c, a) or np.array_equal(c, b))
        write_notes(self.b, 'cartographer')
        np.testing.assert_array_equal(self.cut(trim_of(), False), a)

    def test_the_bake(self):
        a = self.cut(trim_of(), True)
        soup.run(self.b.repo, street(bridge=5.0), BOXES, stages=('bake', 'reach'))
        self.assertFalse(np.array_equal(self.cut(trim_of(), True), a))
        for name in ('reach.npz', 'sa7.spans.npz'):                   # each file on its own, though it says the same
            os.utime(self.b.path('nav', name), ns=(1, 1))
            self.cut(trim_of(), True)

    def test_the_scene(self):
        """An op by mesh: which floor lies on it is the scene's to say."""
        trim = trim_of({'op': 'notfloor', 'names': ['beam*'], 'why': 'a beam'})
        ground = quad(-5, -5, 45, 45, 0.0)
        cuts = []
        for k, top in enumerate((quad(10, 18, 20, 22, 6.0), quad(10, 18, 14, 22, 6.0))):
            top.mesh = 'beam_a'
            with open(self.b.path('scene.pkl'), 'wb') as fh:
                fh.write(b'x' * (k + 1))
            with mock.patch.object(X, 'scene', return_value=scene(ground, top)):
                cuts.append(self.cut(trim, True))
                self.cut(trim, False)
        self.assertFalse(np.array_equal(*cuts))

    def test_the_code(self):
        """Any module of mapgen that is edited: a copy of its folder stands in for it here."""
        for name in ('extract.py', 'notfloor.py', 'raster.py'):
            with open(os.path.join(self.tmp.name, name), 'w') as fh:
                fh.write('a')
        with mock.patch.object(X, '__file__', os.path.join(self.tmp.name, 'extract.py')):
            self.cut(trim_of(), True)
            self.cut(trim_of(), False)
            for name in ('extract.py', 'notfloor.py', 'raster.py'):
                with open(os.path.join(self.tmp.name, name), 'a') as fh:
                    fh.write('b')
                self.cut(trim_of(), True)

    def test_a_damaged_file_is_made_again(self):
        self.cut(trim_of(), True)
        path, = self.files()
        with open(path, 'rb') as fh:
            whole = fh.read()

        def flipped(i):
            return whole[:i] + bytes([whole[i] ^ 0xff]) + whole[i + 1:]
        n = len(whole)
        bad = {'empty': b'', 'half': whole[:n // 2], 'no end': whole[:-1], 'not one': b'no cut' * 9,
               'zeros at the end': whole[:n // 2] + bytes(n - n // 2), 'a pixel': flipped(n // 2), 'the head': flipped(100)}
        for what, data in bad.items():
            with self.subTest(what):
                with open(path, 'wb') as fh:
                    fh.write(data)
                self.cut(trim_of(), True)
                self.cut(trim_of(), False)
        np.savez(path, other=np.zeros(3))
        self.cut(trim_of(), True)

    def test_losing_the_cache_costs_time_only(self):
        self.cut(trim_of(), True)
        folder = self.b.path('geometry', 'cuts')
        shutil.rmtree(folder)
        self.cut(trim_of(), True)
        shutil.rmtree(folder)
        with open(folder, 'w'):                                       # the folder cannot be made
            pass
        self.cut(trim_of(), True)
        os.remove(folder)
        with mock.patch.object(X.np, 'savez', side_effect=OSError('No space left on device')):
            self.cut(trim_of(), True)
        self.assertEqual(self.files(), [])                            # and nothing half written stays

    def test_the_newest_are_kept(self):
        for k in range(X.CUTS + 2):
            self.cut(trim_of({'op': 'cut', 'h': 10.0 + k, 'why': 'x'}), True)
            for p in self.files():                                    # a clear order whatever the disk's clock
                os.utime(p, (os.path.getmtime(p) - 10,) * 2)
        self.assertEqual(len(self.files()), X.CUTS)
        self.cut(trim_of({'op': 'cut', 'h': 10.0 + X.CUTS + 1, 'why': 'x'}), False)
        self.cut(trim_of({'op': 'cut', 'h': 10.0, 'why': 'x'}), True)


class KeepCutTests(unittest.TestCase):
    def test_views_at_once(self):
        """Many writers of one file, in threads (which share a process id) as in processes, and a reader beside them:
        every read finds a whole cut of one writer, and no temporary file stays."""
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'cuts', 'a.npz')
            X.keep_cut(path, np.full((300, 300), 0, np.float32))
            errors = []

            def write(k):
                try:
                    for _ in range(15):
                        X.keep_cut(path, np.full((300, 300), k, np.float32))
                except Exception as e:                                # noqa: BLE001 (reported below)
                    errors.append(e)
            pids = []
            for k in (1, 2):
                pid = os.fork() if hasattr(os, 'fork') else None
                if pid == 0:
                    write(k)
                    os._exit(len(errors))
                if pid:
                    pids.append(pid)
            threads = [threading.Thread(target=write, args=(k,)) for k in (3, 4, 5)]
            for t in threads:
                t.start()
            reads = 0
            while reads < 20 or any(t.is_alive() for t in threads):
                try:
                    with np.load(path) as z:
                        self.assertEqual(np.ptp(z['cut']), 0)
                except PermissionError:                              # Windows, just when it is replaced: kept_cut cuts anew
                    if not osys.WINDOWS:
                        raise
                    continue
                reads += 1
            for t in threads:
                t.join()
            self.assertEqual([os.waitpid(p, 0)[1] for p in pids], [0] * len(pids))
            self.assertEqual(errors, [])
            self.assertEqual(os.listdir(os.path.dirname(path)), ['a.npz'])

    def test_a_stopped_views_file(self):
        """A stopped write leaves no cut, and what a killed one left goes after an hour."""
        with tempfile.TemporaryDirectory() as d:
            def half(fh, cut):
                fh.write(b'half')
                raise KeyboardInterrupt
            with mock.patch.object(X.np, 'savez', half), self.assertRaises(KeyboardInterrupt):
                X.keep_cut(os.path.join(d, 'a.npz'), np.zeros(3))
            self.assertEqual(os.listdir(d), [])
            for name, age in (('old.tmp', 7200), ('young.tmp', 5)):
                p = os.path.join(d, name)
                with open(p, 'w'):
                    pass
                os.utime(p, (os.path.getmtime(p) - age,) * 2)
            X.keep_cut(os.path.join(d, 'a.npz'), np.zeros(3))
            self.assertEqual(sorted(os.listdir(d)), ['a.npz', 'young.tmp'])


if __name__ == '__main__':
    unittest.main()
