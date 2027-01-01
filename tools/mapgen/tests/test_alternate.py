"""Alternates (SPEC 46): the fixed layout and the patch, the built files against somebody's edits, the start, the changes against
the listed places, and a whole run with canned outputs."""
import contextlib
import glob
import itertools
import json
import os
import random
import shutil
import subprocess
import threading
import unittest
from unittest import mock

import numpy as np
import shapely
from lxml import etree

from tools.mapgen import (advance as A, alternate as AL, archive, brief, differs as D, looked, notes as N, ofchecks, oldlabels as OL, ops, osys, prtext, reach, sandbox, session, svgpatch as P,
                          zonefile as Z)
from tools.mapgen.bundle import Bundle, work_root
from tools.mapgen.imgio import json_text
from tools.mapgen.tests import test_run as TR
from tools.mapgen.tests import test_sandbox as TS
from tools.mapgen.tests.test_advance import ME

CUT_CELLS = sandbox.cut_cells                 # the runs of test_run have one of their own
ORIGINAL, ALTERNATE = '901/0', '900/0'
WALL = 'M80,240 L80,80 L880,80 L880,272'
FAR = 'M1200,1200 L1400,1200 L1400,1300'
DRAWING = f'''<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">
  <g id="market-street" data-name="Market Street">
    <rect id="floor-1" class="rm-f-floor_built" x="80" y="80" width="800" height="400"/>
    <path id="wall-1" class="rm-s-wall_built" d="{WALL}"/>
    <path class="rm-s-wall_built" d="{FAR}" id="wall-2"/>
  </g>
</svg>
'''
DECOR = '''<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">
  <g id="market-street"><circle id="fountain" data-layer="landmarks" class="rm-s-landmark" cx="400" cy="300" r="20"/></g>
</svg>
'''
LABELS = {'units': 'px', 'labels': [
    {'id': 'fountain', 'type': 'place', 'anchor': {'map': [400, 300]}, 'label': {'text': 'Fountain'}},
    {'id': 'exit.zone_line:z9', 'type': 'exit', 'anchor': {'map': [40, 280]}, 'label': {'text': 'Out'}}]}
PLACE = {'box': [840, 60, 900, 120], 'squares': 9, 'ground': ['new'], 'new': ['gate_a'], 'gone': [], 'exits': [], 'cell': 'G-1'}
OBJECT = {**PLACE, 'box': [390, 290, 410, 310], 'ground': [], 'cell': 'D-2'}


def moved(text, by=8):
    """The drawing with the wall's corner at the listed place moved."""
    out = text.replace('880,80', f'{880 + by},80')
    assert out != text
    return out


class Layout(unittest.TestCase):
    def test_a_file_formatted_anew_gives_the_same_text(self):
        text = P.layout(DRAWING)
        self.assertEqual(P.layout(text), text)
        inkscape = DRAWING.replace('<svg ', '<svg xmlns:sodipodi="http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd" id="svg9" version="1.1" ').replace(
            '  <g id="market', '<defs id="defs9"/><sodipodi:namedview id="view"/><g id="market').replace(
            f'd="{WALL}"', 'd="m 80.000,240 v -160 h 800 v 192"\n   sodipodi:nodetypes="cccc"').replace('\n', '\r\n')
        self.assertEqual(P.layout(inkscape.encode()), text)
        self.assertEqual(P.layout(P.layout(DRAWING, wrap=True)), text)

    def test_ids_order_and_content_stay(self):
        svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 9 9"><style>.a { fill: red }</style><g id="b"/><g id="a">
          <path id="z" d="M1,1l2.004 0a1 1 0 013 0q1 1 2 2z" transform="translate(1.123456,2)"/><use href="#b" id="&lt;y"/><text id="t">two  <tspan>words</tspan></text></g></svg>'''
        text = P.layout(svg)
        self.assertEqual(text, P.layout(text))
        for part in ('M1,1 L3,1 A1,1 0 0 1 6,1 Q7,2 8,3 Z', 'translate(1.123456,2)', '<g id="b">\n</g>\n<g id="a">', 'id="&lt;y"', '<tspan>words</tspan>', '.a { fill: red }'):
            self.assertIn(part, text)

    def test_numbers_written_close_together(self):
        for given, want in (('translate(1.5.5)', 'translate(1.5,0.5)'), ('matrix(.5 0 0 .5-3.2.7) rotate(30 5 5)', 'matrix(0.5,0,0,0.5,-3.2,0.7) rotate(30,5,5)')):
            self.assertIn(f'transform="{want}"', P.layout(f'<svg xmlns="http://www.w3.org/2000/svg"><path d="M1.5.5-2 3" transform="{given}"/></svg>'))
        self.assertIn('d="M1.5,0.5 L-2,3"', P.layout('<svg xmlns="http://www.w3.org/2000/svg"><path d="M1.5.5-2 3"/></svg>'))
        text = P.layout('<svg xmlns="http://www.w3.org/2000/svg"><rect style="opacity:0.125" stroke-width="1.2e-3" x="1.2349"/><text><tspan>a</tspan> <tspan>b</tspan></text></svg>')
        for part in ('opacity:0.125', 'stroke-width="1.2e-3"', 'x="1.23"', '<tspan>a</tspan> <tspan>b</tspan>'):
            self.assertIn(part, text)

    def test_a_patch_gives_the_other_file_again(self):
        rnd = random.Random(7)
        old = P.layout(DRAWING, wrap=True)
        rows = old.splitlines()
        for _ in range(200):
            new = [r for r in rows if rnd.random() > .1]
            for _ in range(rnd.randrange(4)):
                new.insert(rnd.randrange(len(new) + 1), rnd.choice(['L5,5', '-- x', 'a\u2028b', 'a\x0cb', '@@ -1 +1 @@', '+++ b/c', '']))
            new = '\n'.join(new) + '\n'
            patch = P.make(old, new, 'a/drawing.svg', 'b/drawing.svg')
            self.assertEqual(P.apply(old, P.hunks('head\n' + patch).get('b/drawing.svg', [])), new)
        with self.assertRaises(P.Refused):
            P.apply(old.replace('L880,80', 'L881,80'), P.hunks(P.make(old, moved(old), 'a', 'b'))['b'])

    def test_an_id_used_twice(self):
        self.assertEqual(P.twice(DRAWING), [])
        self.assertEqual(P.twice(DRAWING.replace('wall-2', 'wall-1')), ['wall-1'])

    def test_the_finished_maps_use_no_id_twice(self):
        found = {}
        for p in sorted(glob.glob(os.path.join(TR.REPO, 'zones', '*', '*', 'd[re]*.svg'))):
            with open(p, 'rb') as fh:
                found[os.path.relpath(p, TR.REPO)] = P.twice(fh.read())
        self.assertGreater(len(found), 100)
        self.assertEqual({p: ids for p, ids in found.items() if ids}, {})


class Alternate(TR.Base):
    """900/0, marked an alternate of 901/0, whose finished files are on origin/master."""
    places = [PLACE, OBJECT]

    def setUp(self):
        super().setUp()
        self.of = Bundle(ORIGINAL, self.root)
        os.makedirs(self.of.zone)
        shutil.copy(os.path.join(self.b.zone, 'frame.json'), self.of.zone)
        for name, text in (('drawing.svg', DRAWING), ('decor.svg', DECOR), ('labels.json', json_text(LABELS)), ('trim.json', TR.TRIM),
                           ('map.svg', '<svg/>')):
            self.write(self.of, name, text)
        os.remove(os.path.join(self.b.zone, 'ornaments.json'))
        os.remove(os.path.join(self.b.zone, 'settings.json'))
        for zone, mark in ((900, {'alternate_of': ORIGINAL}), (901, {})):
            with open(os.path.join(self.root, 'zones', str(zone), 'zone.json'), 'w') as fh:
                json.dump({'format': 'remapster-zone/1', 'zone': zone, 'name': 'Test', 'type': 'city', 'maps': [
                    {'id': 0, 'name': 'Test', 'remapster': None, 'image': None, **mark}]}, fh)
        self.commit('the original')
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')

    def commit(self, what, root=None):
        for args in (['add', '-A', '--', 'zones'], ['commit', '-q', '--allow-empty', '-m', what]):
            subprocess.run(['git', '-C', root or self.root, *args], check=True, capture_output=True, env={**os.environ, **ME})

    def write(self, b, name, text):
        with open(os.path.join(b.zone, name), 'wb') as fh:
            fh.write(text.encode() if isinstance(text, str) else text)

    def read(self, name, b=None):
        path = os.path.join((b or self.b).zone, name)
        if not os.path.exists(path):
            return None
        with open(path, 'rb') as fh:
            return fh.read().decode()

    def files(self, b=None):
        return {n: self.read(n, b) for n in (*AL.FILES, AL.PATCH, AL.BUILT)}

    def start(self, places=None):
        with mock.patch('tools.mapgen.differs.compare', return_value={
                'original': ORIGINAL, 'places': self.places if places is None else places, 'plants': .5}):
            return AL.setup(self.b, None)

    def checkout(self, name, *args):
        """Another worktree of the repository, with the same work root, on a branch of its own; its Bundle of the alternate."""
        root = os.path.join(self.canned.name, name)
        self.git('worktree', 'add', '-q', '-b', name, root, *args)
        return Bundle(ALTERNATE, root)

    def edit(self, name='drawing.svg', b=None, by=8):
        text = self.read(name, b)
        text = moved(text, by) if name == 'drawing.svg' else text.replace('cx="400"', f'cx="{400 + by}"')
        self.write(b or self.b, name, text)
        return text


class Files(Alternate):
    def test_the_start(self):
        said = self.start()
        self.assertEqual(said[-1], '900/0: starts from 901/0; nothing to change for: surveyor')
        self.assertEqual((self.read('drawing.svg'), self.read('decor.svg')), (P.layout(DRAWING), P.layout(DECOR)))
        self.assertNotIn('@@', self.read(AL.PATCH))
        self.assertEqual([x['id'] for x in json.loads(self.read('labels.json'))['labels']], ['fountain'])      # not the exit
        self.assertEqual(self.read('trim.json'), TR.TRIM)
        shown = self.git('status', '--porcelain', '-uall', '--', 'zones/900/0')
        for name, there in (('alternate.patch', 1), ('.gitignore', 1), ('labels.json', 1), ('drawing.svg', 0), ('decor.svg', 0), ('.built.patch', 0)):
            self.assertEqual(f'zones/900/0/{name}' in shown, bool(there), name)
        self.assertEqual(AL.ready(self.b), [])
        before = self.files()
        self.assertEqual(self.start(), ['900/0: 2 places differ from 901/0'])                # a second setup starts nothing
        self.assertEqual(self.files(), before)

    def test_only_the_roles_with_something_to_change_work(self):
        self.assertEqual(self.start([OBJECT])[-1], '900/0: starts from 901/0; nothing to change for: surveyor, cartographer')
        self.assertEqual([N.status(self.b, r).get('history', [{}])[-1].get('what') for r in N.ROLES],
                         ['nothing to change: as in 901/0'] * 2 + [None])
        shutil.rmtree(self.b.zone)
        self.git('checkout', '-q', '--', 'zones/900')
        self.assertEqual(self.start([{**OBJECT, 'cut': ['new']}])[-1], '900/0: starts from 901/0; nothing to change for: surveyor')
        shutil.rmtree(self.b.zone)
        self.git('checkout', '-q', '--', 'zones/900')
        self.cover[:] = [TS.COVER_FAILS]
        self.assertIn('nothing to change for: no role', self.start()[-1])

    def test_an_original_that_is_none(self):
        doc = Z.load(900, self.root)
        for of, why in (('900/0', 'which has no files of its own'), ('902/0', 'which has no files of its own|is not finished|frame')):
            doc['maps'][0]['alternate_of'] = of
            with open(Z.path(900, self.root), 'w') as fh:
                json.dump(doc, fh)
            with self.assertRaises((SystemExit, FileNotFoundError)):
                self.start()
            self.assertIsNone(self.read(AL.PATCH))

    def test_another_sheet_is_refused(self):
        frame = self.of.frame()
        frame['record'] = {**frame['record'], 'scale': frame['record']['scale'] + 1}
        self.write(self.of, 'frame.json', json.dumps(frame))
        with self.assertRaisesRegex(SystemExit, 'its sheet does not lie as that of 901/0'):
            self.start()

    def test_an_original_that_is_not_merged(self):
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD~1')
        with self.assertRaisesRegex(SystemExit, '901/0 is not finished on origin/master'):
            self.start()
        self.assertEqual([n for n in self.files().values() if n], [])


class OriginalChecks(Alternate):
    """ofchecks.place: the answers of the checks on the original, in the sandbox of an alternate alone."""
    def place(self, b, name='box'):
        folder = os.path.join(self.canned.name, name)
        os.makedirs(folder, exist_ok=True)
        return ofchecks.place(b, folder, TR.REPO), folder

    def test_they_are_made_once_and_go_into_the_sandbox(self):
        self.start()
        with mock.patch.object(ofchecks, 'answers', return_value={'lint': []}) as made, mock.patch.object(ofchecks, '_key', side_effect=['a', 'a', 'b']):
            for _ in range(3):
                put, folder = self.place(self.b)
                self.assertEqual(put, [ofchecks.FILE])
            self.assertEqual(made.call_count, 2)                       # again when a file of the original or a tool changed
            self.assertEqual(self.place(self.of, 'other')[0], [])      # no alternate
        with open(os.path.join(folder, ofchecks.FILE), encoding='utf-8') as fh:
            self.assertEqual(json.load(fh), {'key': 'b', 'original': ORIGINAL, 'lint': []})

    def test_the_tools_run_on_the_original(self):
        self.start()
        shutil.copy(os.path.join(self.b.zone, 'features.geojson'), self.of.zone)
        self.of.write_features([], 'geometry', 'walkable.geojson')
        doc = ofchecks.answers(self.of, TR.REPO, [])
        self.assertEqual(set(doc), {'reach', 'lint', 'doors', 'leaders', 'decor-check', 'drops'})
        self.assertEqual(len(doc['reach']['islands']), 0 if doc['reach']['exits'] else 1)

    def test_a_failure_stops_nothing(self):
        self.start()
        with mock.patch.object(ofchecks, 'answers', side_effect=RuntimeError('no such file')):
            self.assertEqual(self.place(self.b)[0], [])
        with open(os.path.join(self.b.root, 'log.txt'), encoding='utf-8') as fh:
            self.assertIn('original-checks-failed', fh.read())


class Edits(Alternate):
    """No edit may go without a word."""
    def setUp(self):
        super().setUp()
        self.start()
        self.commit('the alternate begins')

    def test_an_edit_goes_into_the_patch(self):
        for name in AL.FILES:
            text = self.edit(name)
            self.assertEqual(AL.ready(self.b), [f'900/0: alternate.patch now has the edited {name}'])
            self.assertEqual(self.read(name), text)
            os.remove(os.path.join(self.b.zone, name))                 # ... which gives it again
            AL.ready(self.b)
            self.assertEqual(self.read(name), text)
        self.assertEqual(AL.ready(self.b), [])

    def test_a_save_that_changes_no_shape_is_no_edit(self):
        before = self.files()
        self.write(self.b, 'drawing.svg', self.read('drawing.svg').replace('\n<', '\n  <').replace('\n', '\r\n'))
        AL.ready(self.b)
        self.assertEqual(self.files(), before)

    def test_a_fresh_checkout(self):
        self.edit()
        AL.ready(self.b)
        self.commit('edited')
        b = self.checkout('second')
        self.assertIsNone(self.read('drawing.svg', b))
        said = []
        Z.told('900', b.repo, said.append)                             # what every command does with a key
        self.assertEqual(said, ['900/0: built drawing.svg, decor.svg from alternate.patch and 901/0'])
        self.assertEqual(self.files(b), self.files())
        self.assertEqual(self.git('-C', b.repo, 'status', '--porcelain', '--', 'zones'), '')

    def test_a_pull_over_an_edited_file(self):
        """Another computer's patch comes in while the file here has an edit nobody put into the patch."""
        b = self.checkout('second')
        AL.ready(b)
        self.edit(b=b, by=30)
        AL.ready(b)
        self.commit('theirs', b.repo)
        mine = self.edit(by=8)
        self.git('merge', '-q', '--ff-only', 'second')
        before = self.files()
        for call in (lambda: AL.ready(self.b), lambda: Z.told('900', self.root), lambda: ops.fresh(self.b, 'x', self.root),
                     lambda: A._commit(self.b, 'x', self.root, ['zones/900/0'])):
            with self.assertRaises((SystemExit, A.Stop)) as e:
                call()
            self.assertRegex(str(e.exception), 'drawing.svg was edited, and alternate.patch changed since .* Nothing was changed.*mapgen patch 900/0.*--force')
            self.assertEqual(self.files(), before)
        kept = self.files()
        AL.ready(self.b, force=True)                                   # theirs counts
        self.assertIn('L910,80', self.read('drawing.svg'))
        folder, = (d for d in os.listdir(self.b.root) if d.startswith('edited-'))
        with open(os.path.join(self.b.root, folder, 'drawing.svg'), encoding='utf-8') as fh:
            self.assertEqual(fh.read(), mine)
        for name, text in kept.items():
            self.write(self.b, name, text)
        AL.ready(self.b, keep=True)                                    # mine counts
        self.assertEqual(self.read('drawing.svg'), mine)
        self.assertIn('L888,80', self.read(AL.PATCH))

    def test_a_pull_over_an_untouched_file(self):
        b = self.checkout('second')
        AL.ready(b)
        theirs = self.edit(b=b, by=30)
        AL.ready(b)
        self.commit('theirs', b.repo)
        self.git('merge', '-q', '--ff-only', 'second')
        AL.ready(self.b)
        self.assertEqual(self.read('drawing.svg'), theirs)

    def test_an_edit_of_one_file_and_a_pull_of_the_other(self):
        """Also then an editor decides: the patch is one file, and git merged nothing."""
        b = self.checkout('second')
        AL.ready(b)
        self.edit('decor.svg', b)
        AL.ready(b)
        self.commit('theirs', b.repo)
        mine = self.edit()
        self.git('merge', '-q', '--ff-only', 'second')
        with self.assertRaises(SystemExit):
            AL.ready(self.b)
        AL.ready(self.b, keep=True)
        self.assertEqual(self.read('drawing.svg'), mine)
        self.assertIn('cx="408"', self.read('decor.svg'))              # the file nobody edited here follows the patch

    def test_two_worktrees(self):
        """They share the work root; what one built says nothing of the other's files."""
        b = self.checkout('second')
        AL.ready(b)
        mine, theirs = self.edit(by=8), self.edit(b=b, by=30)
        AL.ready(self.b)
        AL.ready(b)
        self.assertEqual((self.read('drawing.svg'), self.read('drawing.svg', b)), (mine, theirs))
        self.assertEqual((AL.ready(self.b), AL.ready(b)), ([], []))

    def test_no_record_of_the_last_build(self):
        """A file from before the record, or copied in by hand: it is never taken for an old build."""
        os.remove(os.path.join(self.b.zone, AL.BUILT))
        mine = self.edit()
        with self.assertRaisesRegex(SystemExit, 'nothing says which alternate.patch it was made from'):
            AL.ready(self.b)
        self.assertEqual(self.read('drawing.svg'), mine)

    def test_a_file_that_cannot_be_read(self):
        for broken in ('<svg xmlns="http://www.w3.org/2000/svg"><g>', ''):
            self.write(self.b, 'drawing.svg', broken)
            with self.assertRaisesRegex(SystemExit, 'cannot be read'):
                AL.ready(self.b)
            self.assertEqual(self.read('drawing.svg'), broken)
        AL.ready(self.b, force=True)
        self.assertEqual(self.read('drawing.svg'), P.layout(DRAWING))

    def test_saved_while_mg_reads(self):
        """An editor saves between mg's look at the file and its writing: the save stays."""
        self.edit()
        make = AL._text

        def slow(*a):
            self.edit(by=1)                                            # 888 to 889: not what mg read
            return make(*a)
        self.write(self.b, 'drawing.svg', self.read('drawing.svg').replace('L888,80', 'L880,80 L888,80'))
        with mock.patch('tools.mapgen.alternate._text', side_effect=slow), self.assertRaisesRegex(SystemExit, 'was saved while'):
            AL.ready(self.b)
        self.assertIn('881,80', self.read('drawing.svg'))
        saved = self.read('drawing.svg')
        with contextlib.suppress(SystemExit):
            AL.ready(self.b)
        self.assertEqual(self.read('drawing.svg'), saved)

    def test_a_branch_without_the_alternate(self):
        """git leaves the built files there, ignored files of a folder it would else remove: they go too, but not an edited one."""
        start = self.git('rev-parse', 'HEAD~1')
        for edited in (False, True):
            self.git('checkout', '-q', start)
            if edited:                                                 # saved after the change of branch, in an open Inkscape say
                self.git('checkout', '-q', '-')
                AL.ready(self.b)
                mine = self.edit()
                self.git('checkout', '-q', start)
            said = AL.ready(self.b)
            self.assertEqual((self.read('drawing.svg'), self.read('decor.svg')), (mine if edited else None, None))
            self.assertIn('stayed, edited since' if edited else 'the files built from it with it', said[0])
            self.git('checkout', '-q', '-')
            if not edited:
                AL.ready(self.b)

    def test_a_drawing_of_its_own_is_never_taken_for_a_built_one(self):
        self.write(self.of, AL.BUILT, self.read(AL.BUILT))
        AL.ready(self.of)
        self.assertEqual(self.read('drawing.svg', self.of), DRAWING)

    def test_a_fresh_run(self):
        mine = self.edit()
        with mock.patch('tools.mapgen.ops.review', create=True), self.assertRaisesRegex(SystemExit, r'(?s)commit or restore these first.*alternate\.patch'):
            ops.fresh(self.b, 'x', self.root)
        self.assertEqual(self.read('drawing.svg'), mine)
        self.commit('edited')
        edited = self.git('rev-parse', 'HEAD')
        ops.fresh(self.b, 'x', self.root)
        self.assertEqual([self.read(n) for n in (*AL.FILES, AL.PATCH, AL.BUILT, AL.IGNORE, 'labels.json')], [None] * 6)
        self.assertIn('L888,80', self.git('show', f'{edited}:zones/900/0/alternate.patch'))       # git has it
        self.start()
        self.assertEqual(self.read('drawing.svg'), P.layout(DRAWING))                              # not the old drawing

    def test_a_fresh_run_keeps_the_places_of_its_own_labels(self):
        """The exits and what differs from the original's; the original's names come back with its files, wherever they are by then."""
        kept = lambda: [x['id'] for x in json.loads(self.read(OL.FILE))['labels']]
        old = json.loads(self.read('labels.json'))
        self.assertIsNone(OL.now(self.b)[0])                                    # the original's names alone
        gate = {'id': 'exit.zone_line:z1', 'type': 'exit', 'anchor': {'map': [44, 280]}, 'label': {'text': 'Out'}, 'note': 'exits: x'}
        self.write(self.b, 'labels.json', json_text({**old, 'labels': old['labels'] + [gate]}))
        self.commit('an exit')
        ops.fresh(self.b, 'x', self.root)
        self.assertEqual(kept(), [gate['id']])
        self.start()
        self.commit('started, and stopped before the decorator')
        ops.fresh(self.b, 'x', self.root)
        self.assertEqual(kept(), [gate['id']])
        self.start()
        for x in old['labels']:
            x['anchor']['map'][0] += 80
        self.write(self.b, 'labels.json', json_text(old))
        self.commit('a name moved')
        ops.fresh(self.b, 'x', self.root)
        self.assertEqual(kept(), ['fountain'])

    def test_two_mg_at_once(self):
        """One has read the first save when the editor saves again: the other mg cannot take that before the first is done."""
        self.edit()
        make, seen = AL._text, []

        def slow(*a):
            self.write(self.b, 'drawing.svg', self.read('drawing.svg').replace('L888,80', 'L899,80'))
            other = threading.Thread(target=lambda: seen.append(AL.ready(self.b)))
            other.start()
            other.join(.3)
            self.assertEqual(seen, [])                                 # it waits
            with mock.patch('tools.mapgen.alternate._text', make):
                return make(*a)
        with mock.patch('tools.mapgen.alternate._text', side_effect=slow), self.assertRaisesRegex(SystemExit, 'was saved while'):
            AL.ready(self.b)
        for t in threading.enumerate():
            if t is not threading.current_thread():
                t.join(5)
        AL.ready(self.b)
        self.assertIn('L899,80', self.read('drawing.svg'))
        self.assertIn('+L899,80', self.read(AL.PATCH))

    def test_two_setups_at_once(self):
        """The second is done, and an editor at work, before the first writes: it writes nothing."""
        for name in (AL.PATCH, AL.IGNORE, AL.BUILT, *AL.FILES):
            os.remove(os.path.join(self.b.zone, name))
        shows = AL._shows_all

        def slow(*a):
            with mock.patch('tools.mapgen.alternate._shows_all', shows):
                self.start()
            self.edit()
            AL.ready(self.b)
            return shows(*a)
        with mock.patch('tools.mapgen.alternate._shows_all', side_effect=slow), self.assertRaisesRegex(SystemExit, 'another setup'):
            self.start()
        self.assertIn('L888,80', self.read('drawing.svg'))
        self.assertIn('+L888,80', self.read(AL.PATCH))
        self.assertEqual(AL.ready(self.b), [])

    def test_the_lock_is_the_same_for_every_shell(self):
        with AL._lock(self.b):
            self.assertEqual(len(glob.glob(os.path.join(work_root(self.root), 'alternate-*.lock'))), 1)

    def test_a_patch_pulled_while_mg_reads(self):
        self.edit()
        make = AL._text
        theirs = self.read(AL.PATCH) + '\n'

        def slow(*a):
            self.write(self.b, AL.PATCH, theirs)
            return make(*a)
        with mock.patch('tools.mapgen.alternate._text', side_effect=slow), self.assertRaisesRegex(SystemExit, 'was saved while'):
            AL.ready(self.b)
        self.assertEqual(self.read(AL.PATCH), theirs)
        self.assertIn('L888,80', self.read('drawing.svg'))

    def test_a_patch_deleted_that_git_never_had(self):
        """The edit is in no other file then: nothing is deleted."""
        self.edit()
        AL.ready(self.b)
        before = self.files()
        for name in (AL.PATCH, AL.IGNORE):
            os.remove(os.path.join(self.b.zone, name))
            with self.assertRaisesRegex(SystemExit, 'git does not have it'):
                AL.ready(self.b)
        self.assertEqual({**self.files(), AL.PATCH: None}, {**before, AL.PATCH: None})

    def test_a_record_that_cannot_be_read(self):
        before = self.files()
        for text in ('', 'alternate 900/0 of 901/0, layout 77\n'):
            self.write(self.b, AL.BUILT, text)
            AL.ready(self.b)
            self.assertEqual(self.files(), before)
            self.write(self.b, AL.BUILT, text)
            mine = self.edit()
            with self.assertRaisesRegex(SystemExit, 'nothing says which'):
                AL.ready(self.b)
            self.assertEqual(self.read('drawing.svg'), mine)
            AL.ready(self.b, force=True)

    def test_a_run_can_be_stopped_with_a_broken_file(self):
        self.write(self.b, 'drawing.svg', '<svg')
        self.assertEqual(Z.told('900', self.root, build=False), ALTERNATE)
        with self.assertRaises(SystemExit):
            Z.told('900', self.root)

    def test_a_fresh_run_that_is_killed(self):
        """After any of its deletions a new setup or a second `fresh` goes on, or says what to do; never a run without a patch."""
        remove = os.remove
        for n in range(1, 12):
            left = [n]

            def dying(path):
                if os.path.dirname(path) == self.b.zone:
                    left[0] -= 1
                    if not left[0]:
                        raise Killed(path)
                remove(path)
            with mock.patch('os.remove', side_effect=dying):
                try:
                    ops.fresh(self.b, 'x', self.root)
                    self.assertGreater(n, 5)
                    return
                except Killed:
                    pass
            with contextlib.suppress(SystemExit):
                self.start()
                self.assertTrue(AL.is_one(self.b), n)
                self.assertEqual([self.read(x) is None for x in ('labels.json', 'trim.json')], [False] * 2, n)
            self.git('checkout', '-q', '--', 'zones/900')
            for name in (*AL.FILES, AL.BUILT):
                with contextlib.suppress(FileNotFoundError):
                    remove(os.path.join(self.b.zone, name))
            AL.ready(self.b)
        self.fail('never without a kill')

    def test_a_patch_changed_by_hand(self):
        self.edit()
        AL.ready(self.b)
        self.write(self.b, AL.PATCH, self.read(AL.PATCH).replace('+L888,80', '+L889,80'))
        with self.assertRaisesRegex(SystemExit, 'gives another drawing.svg than its head says'):
            AL.ready(self.b)
        self.write(self.b, AL.PATCH, self.read(AL.PATCH).replace('layout 1', 'layout 2'))
        with self.assertRaisesRegex(SystemExit, 'not a patch this mapgen can read'):
            AL.ready(self.b)

    def test_a_patch_with_the_marks_of_a_git_conflict(self):
        """Both sides changed the patch: git writes both into it, and mg stops until somebody chose."""
        b = self.checkout('second')
        AL.ready(b)
        self.edit(b=b, by=30)
        AL.ready(b)
        self.commit('theirs', b.repo)
        mine = self.edit()
        AL.ready(self.b)
        self.commit('mine')
        got = subprocess.run(['git', '-C', self.root, 'merge', '-q', 'second'], capture_output=True, env={**os.environ, **ME})
        self.assertEqual(got.returncode, 1)
        self.assertIn('<<<<<<<', self.read(AL.PATCH))
        with self.assertRaises(SystemExit):
            AL.ready(self.b)
        self.assertEqual(self.read('drawing.svg'), mine)
        self.git('checkout', '--theirs', '--', 'zones/900/0/alternate.patch')
        AL.ready(self.b)
        self.assertIn('L910,80', self.read('drawing.svg'))             # mine is in git, on this branch

    def test_a_version_git_does_not_have(self):
        self.write(self.b, AL.PATCH, self.read(AL.PATCH).replace(self.read(AL.PATCH).split('from ')[1][:40], 'f' * 40))
        os.remove(os.path.join(self.b.zone, 'drawing.svg'))
        with self.assertRaisesRegex(SystemExit, 'does not have the version of 901/0.*git fetch'):
            AL.ready(self.b)

    def test_the_original_goes_on(self):
        """A later version of the original changes nothing here."""
        self.edit()
        AL.ready(self.b)
        before = self.files()
        self.write(self.of, 'drawing.svg', DRAWING.replace('wall-2', 'wall-7'))
        self.commit('the original changed')
        os.remove(os.path.join(self.b.zone, 'drawing.svg'))
        AL.ready(self.b)
        self.assertEqual(self.files(), before)

    def test_a_fresh_run_killed_after_its_deletions(self):
        self.commit('the alternate')
        with mock.patch('tools.mapgen.ops.H.mark_fresh', side_effect=Killed), self.assertRaises(Killed):
            ops.fresh(self.b, 'x', self.root)
        ops.fresh(self.b, 'x', self.root)
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones/900'), '')
        self.assertEqual(set(self.files().values()), {None})


class Killed(OSError):
    """mg ends in the middle of its work."""


class Stopped(Alternate):
    """mg is killed before, or halfway through, any of its writes. Run again, it comes to the same end, and what an editor drew is
    in the file, the patch or the run folder all the while."""
    def killed_at(self, n, half):
        """atomic_write that is killed at its n-th call; `half`: with the temporary file left there."""
        count, write = itertools.count(1), AL.atomic_write

        def put(path, data, *a, **k):
            if next(count) == n:
                if half:
                    os.makedirs(os.path.dirname(path), exist_ok=True)
                    with open(f'{path}.tmp1', 'w') as fh:
                        fh.write('hal')
                raise Killed(path)
            return write(path, data, *a, **k)
        return mock.patch('tools.mapgen.alternate.atomic_write', side_effect=put)

    def everywhere(self):
        """Every text an edit may be in."""
        out = [self.read(n) or '' for n in (*AL.FILES, AL.PATCH)]
        for d, _, names in os.walk(self.b.root):
            for n in names if 'edited-' in d else ():
                with open(os.path.join(d, n), encoding='utf-8') as fh:
                    out.append(fh.read())
        return '\n'.join(out)

    def each_kill(self, prepare, call, edits, ends):
        """`call` killed at each of its writes, from the same beginning each time."""
        keep = os.path.join(self.canned.name, 'keep')
        prepare()
        shutil.copytree(self.b.zone, keep)
        for n in range(1, 20):
            for half in (False, True):
                shutil.rmtree(self.b.zone)
                shutil.copytree(keep, self.b.zone)
                for d in os.listdir(self.b.root) if os.path.isdir(self.b.root) else ():
                    shutil.rmtree(os.path.join(self.b.root, d)) if d.startswith('edited-') else None
                try:
                    with self.killed_at(n, half):
                        call()
                    self.assertGreater(n, 1)
                    return
                except Killed:
                    pass
                for e in edits:
                    self.assertIn(e, self.everywhere(), (n, half))
                call()
                for e in edits:
                    self.assertIn(e, self.everywhere(), (n, half))
                self.assertEqual(AL.ready(self.b), [], (n, half))
                ends()
        self.fail('never without a kill')

    def test_the_start(self):
        def ends():
            self.assertEqual(self.read('drawing.svg'), P.layout(DRAWING))
            self.assertEqual(json.loads(self.read('labels.json'))['labels'][0]['id'], 'fountain')
            self.assertEqual(self.git('ls-files', '-o', '--exclude-standard', '--', 'zones/900/0/*.svg'), '')
        self.each_kill(lambda: None, self.start, [], ends)

    def test_an_edit(self):
        def prepare():
            self.start()
            self.edit()
            self.edit('decor.svg')
        self.each_kill(prepare, lambda: AL.ready(self.b), ['L888,80', 'cx="408"'], lambda: self.assertIn('+L888,80', self.read(AL.PATCH)))

    def test_force(self):
        def prepare():
            self.start()
            old = self.files()
            self.edit(by=30)
            AL.ready(self.b)
            new = self.read(AL.PATCH)
            for n in (*AL.FILES, AL.BUILT):
                self.write(self.b, n, old[n])
            self.write(self.b, AL.PATCH, new)
            self.edit()
        self.each_kill(prepare, lambda: AL.ready(self.b, force=True), ['L888,80'], lambda: self.assertIn('L910,80', self.read('drawing.svg')))

    def test_a_build(self):
        def prepare():
            self.start()
            for n in (*AL.FILES, AL.BUILT):
                os.remove(os.path.join(self.b.zone, n))
        self.each_kill(prepare, lambda: AL.ready(self.b), [], lambda: self.assertEqual(self.read('decor.svg'), P.layout(DECOR)))


class LineEndings(Alternate):
    def test_a_checkout_with_autocrlf(self):
        """Git for Windows writes CRLF into the checkout and takes it out again at a commit."""
        self.start()
        self.edit()
        AL.ready(self.b)
        self.commit('the alternate')
        root = os.path.join(self.canned.name, 'windows')
        subprocess.run(['git', 'clone', '-q', '-c', 'core.autocrlf=true', self.root, root], check=True, capture_output=True)
        subprocess.run(['git', '-C', root, 'config', 'user.name', 'x'], check=True)
        b = Bundle(ALTERNATE, root)
        self.assertIn('\r\n', self.read(AL.PATCH, b))
        self.assertIn('\r\n', self.read('drawing.svg', Bundle(ORIGINAL, root)))
        AL.ready(b)
        self.assertEqual([self.read(n, b) for n in AL.FILES], [self.read(n) for n in AL.FILES])
        self.assertEqual(AL.ready(b), [])
        self.write(b, 'drawing.svg', self.read('drawing.svg', b).replace('L888,80', 'L877,80').replace('\n', '\r\n'))      # an editor there
        self.assertEqual(AL.ready(b), ['900/0: alternate.patch now has the edited drawing.svg'])
        self.commit('from Windows', root)
        self.assertEqual(self.git('-C', root, 'show', '--stat', '--format=', 'HEAD').splitlines()[0].split()[0], 'zones/900/0/alternate.patch')
        self.git('pull', '-q', root, 'HEAD')
        AL.ready(self.b)
        self.assertIn('L877,80', self.read('drawing.svg'))
        self.assertNotIn('\r', self.git('show', 'HEAD:zones/900/0/alternate.patch'))


class Records(Alternate):
    """The places in mapgen that ask whether a drawing is new."""
    def test_what_waits_for_the_editor(self):
        self.start()
        self.commit('the alternate')
        self.assertEqual(N.pending(self.b)['cartographer'], [AL.PATCH])
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        self.assertEqual(N.pending(self.b), {})
        self.edit()
        AL.ready(self.b)
        self.assertEqual(N.pending(self.b), {'cartographer': [AL.PATCH], 'decorator': [AL.PATCH]})
        with self.assertRaisesRegex(SystemExit, r'(?s)commit these first.*alternate\.patch'):
            N.approve(self.b, 'cartographer', 'Akaden', 'good')

    def test_a_merged_run_is_archived(self):
        self.start()
        for role, name in (('cartographer', 'drawing.svg'), ('decorator', 'decor.svg'), ('decorator', 'labels.json')):
            folder = os.path.join(sandbox.folder_of(self.b, role), 'out')
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, name), 'w', encoding='utf-8') as fh:       # as the role wrote it, in no fixed layout
                fh.write({'drawing.svg': DRAWING, 'decor.svg': DECOR}.get(name) or self.read(name))
        self.commit('the alternate')
        self.assertFalse(archive.merged(self.b))
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        self.assertTrue(archive.merged(self.b))
        with open(os.path.join(sandbox.folder_of(self.b, 'cartographer'), 'out', 'drawing.svg'), 'w') as fh:
            fh.write(moved(DRAWING))
        self.assertFalse(archive.merged(self.b))

    def test_a_run_without_a_decorator_is_archived(self):
        self.start()
        self.commit('the alternate')
        self.assertFalse(archive.merged(self.b))
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        self.assertTrue(archive.merged(self.b))
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD~1')
        self.assertFalse(archive.merged(self.b))
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        self.edit()                               # the next run's drawing, not merged
        AL.ready(self.b)
        self.assertFalse(archive.merged(self.b))

    def test_a_marked_map_with_a_drawing_of_its_own(self):
        self.write(self.b, 'drawing.svg', DRAWING)
        self.assertEqual(self.start(), ['900/0: marked an alternate of 901/0, but it has a drawing of its own and keeps it'])
        self.assertEqual((self.read('drawing.svg'), self.read(AL.PATCH)), (DRAWING, None))
        self.assertNotIn('What differs', brief.text(self.b, self.root))

    def test_a_drawing_that_git_does_not_see(self):
        """A start that was stopped, and an edit after it."""
        self.write(self.b, 'drawing.svg', DRAWING)
        self.write(self.b, AL.IGNORE, '/drawing.svg\n')
        with self.assertRaisesRegex(SystemExit, 'hides from git'):
            self.start()
        self.assertEqual(self.read('drawing.svg'), DRAWING)

    def test_a_built_file_is_as_old_as_the_patch(self):
        self.start()
        path = os.path.join(self.b.zone, 'drawing.svg')
        self.assertEqual(AL.dated(self.b, path), os.path.join(self.b.zone, AL.PATCH))
        for other in (os.path.join(self.b.zone, 'labels.json'), os.path.join(self.of.zone, 'drawing.svg')):
            self.assertEqual(AL.dated(Bundle(ORIGINAL, self.root) if '901' in other else self.b, other), other)

    def test_the_flood_starts_where_the_original_s_does(self):
        client, seen = mock.Mock(), []
        rid = lambda kind: mock.Mock(kind=kind)
        boxes = {900: [rid('_')], 901: [rid('z')]}
        frame = {**self.b.frame(), 'params': {'reach': 'on'}}
        with mock.patch('tools.mapgen.reach.rid_boxes', side_effect=lambda c, z: list(boxes.get(z, boxes[900]))), \
                mock.patch.object(Bundle, 'frame', return_value=frame), mock.patch('tools.mapgen.reach.cell_u2', return_value=1), \
                mock.patch('tools.mapgen.reach.B.load_spans'), \
                mock.patch('tools.mapgen.reach.flood_bake', side_effect=lambda m, p, b, *a, **k: seen.append([x.kind for x in b]) or (_ for _ in ()).throw(Killed())):
            for zone, kind in ((900, '_'), (900, 'z'), (901, '_')):
                boxes[zone] = [rid(kind)] if zone == 900 else boxes[zone]
                with self.assertRaises(Killed):
                    reach.build(self.b, client, {})
        self.assertEqual(seen, [['_', 'z'], ['z'], ['z']])

    def test_the_flood_starts_at_the_zone_s_own_exits(self):
        """The original has zone lines alone, and rocks shut them off here: 41/0. A lone ledge lies over the exit's spot."""
        client, seen = mock.Mock(), []
        box = lambda kind: reach.Box(kind, kind, 0, 0, 0, (1, 1, 1))
        # a field of 8 by 8 cells at height 0, a ledge of 2 by 2 at height 5 over its cells (3..4, 3..4)
        cells = sorted([(j, i, 0) for j in range(8) for i in range(8)] + [(j, i, 5) for j in (3, 4) for i in (3, 4)])
        at = {c: k for k, c in enumerate(cells)}
        j, i, y = np.array(cells).T
        nbr = np.array([[at.get((b + dj, a + di, h), -1) for di, dj in reach.DIRS] for b, a, h in cells])
        spans = {'i': i, 'j': j, 'y': y, 'area': np.full(len(y), reach.B.AREA_FLOOR), 'nbr': nbr, 'bmin': np.array([0., 0., 0.]),
                 'cs': 1.0, 'ch': 1.0, 'width': 8, 'height': 8}
        frame = {**self.b.frame(), 'params': {'reach': 'on', 'wade': True}}
        exits = [{'marker': 'dynamis_threshold', 'map': 0, 'x': 4., 'y': 4.}, {'marker': 'far', 'map': 0, 'x': 90., 'y': 4.},
                 {'marker': 'other map', 'map': 1, 'x': 4., 'y': 4.}]
        lent = {901: [box('z')]}
        for own, original, want in ((exits, 'z', []), (exits[1:], 'z', ['z']), ([], 'z', ['z']), (exits, '_', ['_'])):
            lent[901] = [box(original)]
            with open(os.path.join(self.root, 'zones', '900', 'exits.json'), 'w') as fh:
                json.dump({'format': 'remapster-exits/1', 'zone': 900, 'exits': own}, fh)
            with mock.patch('tools.mapgen.reach.rid_boxes', side_effect=lambda c, z: list(lent.get(z, []))), \
                    mock.patch.object(Bundle, 'frame', return_value=frame), mock.patch('tools.mapgen.reach.cell_u2', return_value=1), \
                    mock.patch('tools.mapgen.reach.B.load_spans', return_value=spans), \
                    mock.patch('tools.mapgen.reach.flood_bake', side_effect=lambda m, p, b, *a, **k: seen.append((b, a[-1])) or (_ for _ in ()).throw(Killed())), \
                    self.assertRaises(Killed):
                reach.build(self.b, client, {})
            self.assertEqual([b.kind for b in seen[-1][0]], want)
            self.assertEqual(len(seen[-1][1]), 0 if want else 1)
        (name, at), = seen[0][1]
        self.assertEqual((name, set(y[at])), ('dynamis_threshold', {0}))           # the field, not the ledge
        spans['nbr'] = np.where((i[:, None] == 1) & (i[nbr] == 2) | (i[:, None] == 2) & (i[nbr] == 1), -1, nbr)      # a barricade, 40/0: 16 places before it, 48 behind
        with mock.patch.object(reach, 'TENTH', .5):
            for off, both in ((1, False), (3, True)):
                (name, at_), = reach.entrances(spans, {'wade': True}, [('a', .5, 4.)], off)
                self.assertEqual(bool((i[at_] > 1).any()), both, off)
        spans['nbr'] = nbr
        params = {'wade': True, 'climb': 1, 'agent_height': 2, 'min_piece': 1, 'min_unreached': 1}
        spans.update(h=np.full(len(y), 9), oi=[], oj=[], obot=[], otop=[])
        out, told = reach.flood_bake(spans, params, [], 1, (), True, [(name, at)])
        self.assertEqual((set(y[out['reached']]), int(out['reached'].sum()), told['fallback']), ({0}, 64, None))


class Changes(Alternate):
    def test_a_filled_hole_and_a_turned_symbol(self):
        """Neither has a line or a box that the original lacks."""
        hole = 'M2000,1500 L1500,1500 L1500,2000 L2000,2000 Z'
        ring = f'<path id="floor-2" class="rm-f-floor_built" fill-rule="evenodd" d="M1400,1400 L2040,1400 L2040,2040 L1400,2040 Z {hole}"/>'
        rock = '<use id="rock" href="#rm-rock" data-layer="decorations" x="500.3" y="600" width="40.7" height="40.7"{}/>'
        self.write(self.of, 'drawing.svg', DRAWING.replace('</g>', ring + '</g>'))
        self.write(self.of, 'decor.svg', DECOR.replace('</g>', rock.format('') + '</g>'))
        self.commit('a hole and a rock')
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        self.start()
        self.assertEqual(D.changes(self.b)[0], [])
        drawing, decor = self.read('drawing.svg'), self.read('decor.svg')
        self.write(self.b, 'drawing.svg', drawing.replace('</g>', f'<path id="floor-3" class="rm-f-floor_built" d="{hole}"/></g>'))
        for turn in ('translate(1041.3,0) scale(-1,1)', 'rotate(90,520.65,620.35)'):
            self.write(self.b, 'decor.svg', decor.replace('id="rock"', f'id="rock" transform="{turn}"'))
            AL.ready(self.b)
            self.assertEqual([(f['what'], f['id']) for f in D.changes(self.b)[0]], [('new', 'floor-3'), ('changed', 'rock')], turn)

    def test_rocks_that_close_a_way(self):
        """Seen as plants, on floor that both maps have: the way is new where the other map's rocks were."""
        x, y = np.meshgrid(np.arange(0, 60.), np.arange(0, 60.))
        floor = np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1)
        rocks = np.array([(u, v, h) for u in np.arange(28, 33, .5) for v in np.arange(10, 41, .5) for h in range(1, 8)])
        side = lambda *solid: {'solid': np.concatenate([floor, *solid]), 'floor': floor, 'things': np.zeros((0, 3)), 'plants': np.zeros((0, 3)),
                               'names': np.array([], str)}
        way = np.zeros((2048, 2048), bool)
        way[0:480, 0:480] = True
        shut = way.copy()
        shut[80:328, 224:264] = False
        with mock.patch('tools.mapgen.differs.project', side_effect=lambda f, u, v: (2 * u, 2 * v)), \
                mock.patch('tools.mapgen.compose.Drawing'), mock.patch('tools.mapgen.differs._mask', return_value=np.ones_like(way)), \
                mock.patch('tools.mapgen.differs.lone_exits', return_value=[]):
            for mine, other, said in ((way, shut, 'new'), (shut, way, 'gone'), (way, way, None)):
                closed = {id(way): (), id(shut): (rocks,)}
                with mock.patch('tools.mapgen.differs._side', side_effect=[side(*closed[id(mine)]), side(*closed[id(other)])]), \
                        mock.patch('tools.mapgen.differs._ground', side_effect=lambda b, *k: np.zeros_like(way) if k == ('unreached',) else
                                   mine if b is self.b else other):
                    places = D.compare(self.b, self.of)['places']
                self.assertEqual([p['ground'] for p in places], [[said]] if said else [])

    def test_the_same_place_elsewhere_in_the_world(self):
        """As the isle of 4/2 on 44/1: the original's points and boxes go where the alternate has the place, and other ground is refused."""
        floor = self.grid(0, 240)
        rock = np.array([(u, v, h) for u in np.arange(100, 110, .5) for v in np.arange(100, 110, .5) for h in range(1, 6)])
        away = (100., -50., 0.)                   # 40 and 20 map units at .4 to the yalm
        walked = self.part(0, 480), self.part(0, 480) & ~self.part(200, 220, 200, 220)
        places, _ = self.compared((floor,), (floor + away, rock + away), walked=walked, off=((0, 0), (40, 20)))
        here, _ = self.compared((floor,), (floor, rock), walked=walked)
        self.assertEqual([p['ground'] for p in places], [['new']])
        self.assertEqual(places, here)
        with self.assertRaisesRegex(SystemExit, 'its sheet does not lie as that of 901/0'):
            self.compared((floor[floor[:, 0] < 100],), (floor + away,), off=((0, 0), (40, 20)))

        frame = self.of.frame()
        frame['record'] = {**frame['record'], 'off_x': frame['record']['off_x'] + 40 * frame['s'], 'off_y': frame['record']['off_y'] + 20 * frame['s']}
        self.write(self.of, 'frame.json', json.dumps(frame))
        with mock.patch('tools.mapgen.reach.rid_boxes', side_effect=lambda c, z: [reach.Box('z', 'z', 100, 100, 0, (1, 1, 1))] if z == 901 else []):
            box, = reach.zone_boxes(self.b, None)[1]
        self.assertAlmostEqual(box.x, 60)
        self.assertAlmostEqual(box.n, 120)

    def compared(self, mine, other, whole=(None, None), walked=None, shown=None, scale=.4, cut=(False, False), off=((0, 0), (0, 0))):
        """The places of two sides, each given as the points of (its solids that are floor, those that stand on it); `whole` the same of their
        zones. 2 px a yalm. `walked`: the walked floor of both; `shown`: what the original's drawing shows."""
        def side(floor, *solid):
            return {'solid': np.concatenate([floor, *solid]), 'floor': floor, 'things': np.zeros((0, 3)), 'plants': np.zeros((0, 3)), 'names': np.array([], str)}
        everywhere = np.zeros((2048, 2048), bool)
        everywhere[:480, :480] = True
        walked = walked or (everywhere, everywhere)
        frames = [{'s': scale, 'cut': {'whole': not c}, 'record': {'off_x': x, 'off_y': y}} for c, (x, y) in zip(cut, off)]
        sides = {(k, w): side(*x) for w, row in ((False, (mine, other)), (True, whole)) for k, x in enumerate(row) if x}
        asked = []

        def get(b, client, whole=False, move=(0, 0)):
            asked.append((b.map, whole))
            return {k: v if k == 'names' else v + (*move, 0) for k, v in sides[int(b is not self.b), whole].items()}
        with mock.patch('tools.mapgen.differs.project', side_effect=lambda f, u, v: (.5 * u, .5 * v)), \
                mock.patch.object(self.b, 'frame', return_value=frames[0]), mock.patch.object(self.of, 'frame', return_value=frames[1]), \
                mock.patch('tools.mapgen.compose.Drawing', return_value=shown or mock.MagicMock()), \
                mock.patch('tools.mapgen.differs.lone_exits', return_value=[]), mock.patch('tools.mapgen.differs._side', side_effect=get), \
                mock.patch('tools.mapgen.differs._ground', side_effect=lambda b, *k: np.zeros_like(everywhere) if k == ('unreached',) else
                           walked[int(b is not self.b)]):
            if shown is None:
                with mock.patch('tools.mapgen.differs._mask', return_value=np.ones_like(everywhere)):
                    return D.compare(self.b, self.of)['places'], asked
            return D.compare(self.b, self.of)['places'], asked

    @staticmethod
    def grid(x0, x1, y0=0, y1=240):
        x, y = np.meshgrid(np.arange(x0, x1, 1.), np.arange(y0, y1, 1.))
        return np.stack([x.ravel(), y.ravel(), 0 * x.ravel()], 1)

    @staticmethod
    def part(x0, x1, y0=0, y1=480):
        out = np.zeros((2048, 2048), bool)
        out[y0:y1, x0:x1] = True
        return out

    def test_floor_that_only_the_cut_leaves_out(self):
        """The floor right of 120 yalms is on another map of the zone here: not gone, if the zone has it; gone, if not."""
        full, left = self.grid(0, 240), self.grid(0, 120)
        walked = self.part(0, 240), self.part(0, 480)
        for zone, ground, cut in ((full, [], ['gone']), (left, ['gone'], None)):
            places, asked = self.compared((left,), (full,), ((zone,), None), walked, cut=(True, False))
            self.assertEqual([(p['ground'], p.get('cut')) for p in places], [(ground, cut)])
            self.assertLessEqual(abs(places[0]['box'][0] - 240), 8)
            self.assertEqual(asked, [(self.b.map, False), (self.of.map, False), (self.b.map, True)])       # an uncut zone is read once
        places, _ = self.compared((full,), (left,), (None, (full,)), walked[::-1], cut=(False, True))
        self.assertEqual([(p['ground'], p['cut']) for p in places], [([], ['new'])])
        self.assertIn('ground the game has in both, here on this map', D._told(places[0]))
        self.start([{**OBJECT, 'cut': ['new']}])
        self.assertIn('neither new nor gone', brief.text(self.b, self.root))
        self.assertIn('At 1 the game has the same ground in both', D.changes_text(self.b))

    def test_a_room_and_a_shaded_way_of_the_original_are_floor_it_shows(self):
        """Not only what its floor shows: else a house that is gone is listed by its furniture, or not at all."""
        full, less = self.grid(0, 240), self.grid(0, 240)
        less = less[~((less[:, 0] >= 100) & (less[:, 0] < 140) & (less[:, 1] >= 100) & (less[:, 1] < 140))]
        walked = self.part(0, 480) & ~self.part(200, 280, 200, 280), self.part(0, 480)
        room = etree.fromstring('<path xmlns="http://www.w3.org/2000/svg" d="M50,50 L70,50 L70,70 L50,70 Z"/>')
        for group in ('interiors', 'context', None):
            shown = mock.MagicMock()
            shown.floors = {0: shapely.box(0, 0, 120, 120) - shapely.box(50, 50, 70, 70)}
            shown.lines.side_effect = lambda g: [(room, [])] if g == group else []
            places, _ = self.compared((less,), (full,), walked=walked, shown=shown)
            self.assertEqual([p['ground'] for p in places], [['gone']] if group else [], group)

    def test_a_small_place_on_a_map_of_a_small_scale(self):
        """Two squares: enough where they cover 45 square yalms, and too few where they are only a crate."""
        floor = self.grid(0, 240)
        rocks = np.array([(u, v, h) for u in np.arange(100.5, 103.5, .5) for v in np.arange(100.5, 101.5, .5) for h in range(1, 6)])
        walked = self.part(0, 480), self.part(0, 480) & ~self.part(200, 208, 200, 204)
        for scale, n in ((.2, 1), (.8, 0)):
            places, _ = self.compared((floor,), (floor, rocks), walked=walked, scale=scale)
            self.assertEqual(len(places), n, (scale, places))

    def test_each_change_against_the_listed_places(self):
        self.start()
        text = self.read('drawing.svg').replace('L1400,1300', 'L1400,1350').replace(
            '</g>', '<path id="wall-3" class="rm-s-wall_built" d="M850,70 L890,110"/>\n</g>')
        self.write(self.b, 'drawing.svg', moved(text))
        labels = {'units': 'px', 'labels': [{**LABELS['labels'][0], 'id': 'gate', 'anchor': {'map': [870, 90]}}, LABELS['labels'][1]]}
        self.write(self.b, 'labels.json', json.dumps(labels))
        AL.ready(self.b)
        found, still = D.changes(self.b)
        self.assertEqual([(f['what'], f['id'], f['places'], f['beside'] is None) for f in found], [
            ('new', 'wall-3', [1], True), ('changed', 'wall-1', [1], False), ('changed', 'wall-2', [], False),
            ('new', 'gate', [1], True), ('gone', 'fountain', [2], True)])
        self.assertEqual(still, [])
        self.assertEqual(found[2]['beside'], [1400, 1301, 1400, 1350])         # only the part that moved
        text = D.changes_text(self.b)
        self.assertIn('| 1 | G-1 | new ground; new: `gate_a` | new `wall-3` (walls); changed `wall-1` (walls); new `gate` (labels) |', text)
        self.assertIn('- changed `wall-2` (walls): K-10, the part at (1400, 1301) to (1400, 1350)', text)

    def test_the_spots_of_its_first_review(self):
        """Every listed place, exit, change and finding lies whole in some spot, none wider than SPOT unless it is one piece."""
        long = {**OBJECT, 'box': [200, 1500, 900, 1560]}
        self.start([PLACE, OBJECT, long])
        self.edit()
        AL.ready(self.b)
        with mock.patch.object(D, '_exits', return_value=[(1000, 1000)]):
            spots = D.spots(self.b, [('F007', [1700, 1700, 1720, 1720])])
        self.assertEqual(list(spots), [f'S{n}' for n in range(1, len(spots) + 1)])
        self.assertTrue(all(max(b[2] - b[0], b[3] - b[1]) <= D.SPOT for b in (s['box'] for s in spots.values())), spots)
        within = lambda b: [n for n, s in spots.items() if s['box'][0] <= b[0] and s['box'][1] <= b[1] and s['box'][2] >= b[2] and s['box'][3] >= b[3]]
        for name, box in (('place 1', PLACE['box']), ('place 2', OBJECT['box']), ('exit', [976, 976, 1024, 1024]), ('F007', [1700, 1700, 1720, 1720])):
            self.assertTrue([n for n in within(box) if name in spots[n]['for']], (name, spots))
        self.assertEqual(sum('place 3' in s['for'] for s in spots.values()), 3)
        for f in D.changes(self.b)[0]:
            self.assertTrue([1 for s in spots.values() if f'{f["what"]} {f["id"]}' in s['for']], f)
        for a, z in ((0, 208), (.5, 208.5), (3.4, 211.3), (7.2, 720.9)):         # a piece of a change has no whole numbers
            for s in D.spots(self.b, [('F008', [600 + a, 1800, 600 + z, 1820])]).values():
                self.assertLessEqual(s['box'][2] - s['box'][0], D.SPOT)

    def test_no_change(self):
        self.start()
        self.assertEqual(D.changes(self.b)[0], [])
        self.assertEqual(D.changes(self.b), ([], [1, 2]))
        os.rename(self.b.path(*D.FILE), self.b.path(*D.FILE) + '.away')
        with self.assertRaisesRegex(SystemExit, 'mapgen setup 900/0'):
            D.changes_text(self.b)
        os.rename(self.b.path(*D.FILE) + '.away', self.b.path(*D.FILE))
        self.assertIn('2 of 2. Of them these have new or gone ground, or an exit that is: 1.', D.changes_text(self.b))

    def test_a_wall_cut_in_two(self):
        """Its pieces are new at the gate alone; a piece drawn in another way is new as a whole."""
        self.start()
        cut = self.read('drawing.svg').replace('L1400,1200', 'L1390,1200').replace('L1400,1300', '')
        self.assertNotEqual(cut, self.read('drawing.svg'))
        for look, box in (('', None), (' data-unreached="1"', [1400, 1200, 1400, 1300])):
            self.write(self.b, 'drawing.svg', cut.replace('</g>', f'<path id="wall-3" class="rm-s-wall_built"{look} d="M1400,1200 L1400,1300"/>\n</g>'))
            AL.ready(self.b)
            found = {f['id']: f['box'] for f in D.changes(self.b)[0]}
            self.assertEqual(found.pop('wall-3', None), box)
            self.assertEqual(found, {'wall-2': [1391, 1200, 1400, 1300] if look else [1391, 1200, 1399, 1200]})

    def test_the_brief_and_the_pull_request(self):
        self.start()
        self.assertIn('| 1 | G-1 | (840, 60) to (900, 120) | new ground; new: `gate_a` |', brief.text(self.b, self.root))
        self.assertEqual(D.brief_lines(self.of), [])
        self.edit()
        AL.ready(self.b)
        self.assertEqual(prtext.against_original(self.of), [])
        said = '\n'.join(prtext.against_original(self.b))
        self.assertIn('- Of 2 places where the game differs, 1 have no change on the map.', said)


class Run(Alternate):
    def test_a_whole_run(self):
        """The surveyor has nothing to do; the cartographer changes a wall; git gets the patch and never the built files."""
        self.start()
        self.commit('the alternate begins')
        self.can('cartographer', 1, **{'drawing.svg': moved(DRAWING)})
        self.can('decorator', 1, **{'decor.svg': DECOR, 'labels.json': TR.LABELS})
        self.review(1, [TR.MED])
        self.can('cartographer', 2, **{'drawing.svg': moved(DRAWING, 16)})
        self.can('decorator', 2, **{'decor.svg': DECOR, 'labels.json': TR.LABELS})
        self.review(2, changes=TR.FIXED)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['cartographer1', 'decorator1', 'reviewer1', 'cartographer2', 'decorator2', 'reviewer2'])
        self.assertIn('L896,80', self.read(AL.PATCH))
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
        self.assertEqual(self.git('ls-files', 'zones/900/0/d*.svg'), '')
        with open(os.path.join(self.b.root, 'review-in', D.MD), encoding='utf-8') as fh:
            self.assertIn('changed `wall-1` (walls)', fh.read())
        box = os.path.join(self.b.root, 'review-in')
        self.assertTrue(os.path.exists(os.path.join(box, 'original.svg')))
        self.assertIsNone(sandbox._spots(self.of, box, 'all'))         # any other map has cells
        with open(os.path.join(self.b.root, 'pr', 'body.md'), encoding='utf-8') as fh:
            self.assertIn('### Changes against the original', fh.read())
        self.assertEqual(self.step(), 0)                               # nothing more to do
        b = self.checkout('second')                                    # another computer takes the branch: nothing is out of date
        AL.ready(b)
        self.assertEqual(self.files(b), self.files())

    def test_the_cells_and_spots_of_its_reviews(self):
        """cut_cells: the first review of a run needs the spots and the whole map, every later one cells, and no spots.json then."""
        self.start()
        self.edit()
        AL.ready(self.b)
        box, asked = os.path.join(self.b.root, 'review-in'), []
        os.makedirs(os.path.join(box, 'views', 'cells'))
        with open(os.path.join(box, 'views', 'cells', 'index.json'), 'w') as fh:
            json.dump({'drawn': ['A-1', 'B-1', 'C-1']}, fh)
        for cells in ('all', ['B-1']):
            with mock.patch.object(sandbox, '_index_cells', return_value=('', cells, True)), mock.patch.object(
                    sandbox, '_cells_py', side_effect=lambda *a: asked.append(a[4:]) or (True, '')), mock.patch(
                    'tools.mapgen.session.update_run') as put, mock.patch('tools.mapgen.session.step'):
                CUT_CELLS(self.b, box)
            e = put.call_args.kwargs
            self.assertEqual(asked[-1], tuple(e['cells_needed']))
            self.assertEqual(os.path.exists(os.path.join(box, looked.SPOTS)), cells == 'all')
            if cells == 'all':
                self.assertEqual((e['cells_needed'][0], e['cells_needed'][-1], list(e['spots'])), ('S1', 'whole', e['cells_needed']))
                self.assertIn('Cells changed: listed below', session.round_text(self.b, 'reviewer', entry={'round': 1, **e, 'cells_changed': 'all'}))
            else:
                self.assertEqual((e['cells_needed'], e['spots']), (['B-1'], None))

    def test_an_id_used_twice_goes_back(self):
        self.start()
        self.commit('the alternate begins')
        self.can('cartographer', 1, **{'drawing.svg': DRAWING.replace('wall-2', 'wall-1')})
        self.can('cartographer', 2, **{'drawing.svg': DRAWING})
        self.can('decorator', 1, **{'decor.svg': DECOR, 'labels.json': TR.LABELS})
        self.review(1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertIn('the id wall-1 is there twice', self.message('cartographer', 2))


if __name__ == '__main__':
    unittest.main()
