"""SPEC 28: agent/svgq.py (the SVGs by element: list, show, at, floor, edits in out/ only, lint, diff, labels and
labelspot) and measure.py's profile and line, alone and in the sandboxes agent-in fills."""
import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import numpy as np
from shapely.geometry import box

from tools.mapgen import draw, sandbox
from tools.mapgen.tests import fixtures as FX
from tools.mapgen.tests import test_sandbox as TS
from tools.mapgen.tests.test_ximap import load

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
Q = load(os.path.join(HERE, '..', 'agent', 'svgq.py'), 'svgq')

CSS = '<defs><style id="rm-tokens">.rm-s-wall_built{stroke:#000}</style></defs>'
# A street in px: a floor with a hole, walls with a door opening (16 px), a near miss (4 px), a loose end, a stub,
# a sliver of floor; a room; an element whose id ends in d (the reviewer's regex read `id="` as `d="`).
DRAWING = f'''<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">
{CSS}
<g id="market" data-name="Market">
  <path id="floor-1" class="rm-f-floor_built" d="M100,100 L500,100 L500,300 L100,300 Z M200,150 L240,150 L240,190 L200,190 Z"/>
  <path id="floor-2" data-layer="floor-L1" class="rm-f-floor_built" d="M300,120 L380,120 L380,180 L300,180 Z"/>
  <polyline id="wall-1" class="rm-s-wall_built" points="100,300 100,100 300,100"/>
  <polyline id="wall-2" class="rm-s-wall_built" points="316,100 500,100 500,300"/>
  <polyline id="wall-3" class="rm-s-wall_built" points="500,300 300,300"/>
  <polyline id="wall-4" class="rm-s-wall_built" points="296,300 100,300"/>
  <polyline id="wall-5" class="rm-s-wall_built" points="400,200 400,250"/>
  <polyline id="wall-6" class="rm-s-wall_built" points="150,250 152,250"/>
  <path id="wall-7" data-layer="walls-hidden" class="rm-s-wall_built" d="M300,120 Q340,60 380,120"/>
  <polyline id="wall-8" class="rm-s-wall_built" points="500,100 600,100 600,200"/>
  <polyline id="wall-9" class="rm-s-wall_built" points="600,220 600,300 500,300"/>
  <path id="floor-3" class="rm-f-floor_built" d="M600,400 L602,400 L602,440 L600,440 Z"/>
</g>
<g id="room-5" data-name="Room 5">
  <polygon id="floor-4" data-layer="interiors" class="rm-s-detail" points="700,100 900,100 900,250 700,250"/>
  <line id="wall-word" class="rm-s-wall_built" x1="250" y1="320" x2="350" y2="320"/>
</g>
</svg>
'''
DECOR = f'''<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">
{CSS}
<g id="market" data-name="Market">
  <g id="flight.east" data-layer="stairs"><desc>treads</desc><line class="rm-s-step" x1="420" y1="110" x2="420" y2="160"/><line class="rm-s-step" x1="430" y1="110" x2="430" y2="160"/></g>
  <use id="door.shop" data-layer="doors" href="#rm-door" x="296" y="95" width="24" height="10" transform="rotate(90 308 100)"/>
</g>
</svg>
'''
# map units: the same street at a quarter the size, in the layer layout of a composed map
MAP = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><g id="walls"><g id="walls.gen.L0">
<polyline id="wall-1" points="25,75 25,25 75,25"/></g></g></svg>
'''
LABELS = {'units': 'px', 'labels': [
    {'id': 'place.market', 'type': 'place', 'anchor': {'map': [300, 240]}, 'label': {'text': 'Market'},
     'note': 'gamemap: x'},
    {'id': 'shop.gems', 'type': 'building', 'anchor': {'map': [800, 150]}, 'room': 5,
     'label': {'text': 'Gems by Kshama', 'offset': [60, 0], 'align': 'left'},
     'leader': {'points': [[30, 0]], 'shape': 'elbow', 'start': 'dot'}, 'note': 'gamemap: x'},
    {'id': 'place.across', 'type': 'place', 'anchor': {'map': [300, 320]}, 'label': {'text': 'Across'},
     'note': 'gamemap: x'}]}


class Folder(unittest.TestCase):
    """A sandbox-like folder: drawing.svg, decor.svg, labels.json, frame.json (3.2 px a yalm) and out/."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.dir, 'out'))
        for name, text in (('drawing.svg', DRAWING), ('decor.svg', DECOR), ('map.svg', MAP)):
            with open(self.path(name), 'w') as fh:
                fh.write(text)
        for name, doc in (('labels.json', LABELS), ('frame.json', {'px_per_yalm': 3.2, 'units': 'px'}),
                          ('exits.json', {'exits': []})):
            with open(self.path(name), 'w') as fh:
                json.dump(doc, fh)
        with open(self.path('MANIFEST.txt'), 'w') as fh:
            fh.write('# role: cartographer\n')
        self.old = Q.HERE
        Q.HERE = self.dir

    def tearDown(self):
        Q.HERE = self.old
        shutil.rmtree(self.dir)

    def path(self, *p):
        return os.path.join(self.dir, *p)

    def run_q(self, *args, code=0):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            got = Q.main([str(a) for a in args])
        self.assertEqual(got, code, err.getvalue())
        self.err = err.getvalue()
        return out.getvalue()

    def json_q(self, *args):
        return json.loads(self.run_q(*args, '--json'))


class ReadTests(Folder):
    def test_list_finds_lines_crossing_the_box(self):
        """wall-1 has no point in the box but runs through it (the reviewers' listing missed such elements)."""
        rows = self.json_q('list', '--box', 90, 180, 110, 200)
        ids = {r['id'] for r in rows}
        self.assertIn('wall-1', ids)
        self.assertIn('floor-1', ids)
        self.assertNotIn('wall-2', ids)
        w = next(r for r in rows if r['id'] == 'wall-1')
        self.assertEqual((w['element'], w['layer'], w['area'], w['points'], w['file']),
                         ('polyline', 'walls', 'market', 3, 'drawing.svg'))
        self.assertEqual(w['bounds'], [100, 100, 300, 300])

    def test_list_layers_and_files(self):
        rows = self.json_q('list', '--layer', 'walls-hidden,floor')
        self.assertEqual(sorted(r['id'] for r in rows), ['floor-1', 'floor-2', 'floor-3', 'wall-7'])
        self.assertEqual(next(r for r in rows if r['id'] == 'floor-2')['layer'], 'floor-L1')
        curve = next(r for r in rows if r['id'] == 'wall-7')
        self.assertLess(curve['bounds'][1], 120)               # the curve bows up past its ends
        treads = self.json_q('list', '--layer', 'stairs')
        self.assertEqual([(r['group'], r['file']) for r in treads], [('flight.east', 'decor.svg')] * 2)
        self.assertEqual(self.json_q('list', '--area', 'room-5', '--layer', 'L1'), [])
        self.assertIn('2 elements', self.run_q('list', '--layer', 'stairs'))

    def test_id_ending_in_d(self):
        r = self.json_q('show', 'wall-word')[0]
        self.assertEqual(r['coords'], [[[250, 320], [350, 320]]])
        self.assertEqual(r['length'], 100)

    def test_show_group_and_transformed_use(self):
        g = self.json_q('show', 'flight.east')[0]
        self.assertEqual(len(g['children']), 2)
        self.assertEqual(g['bounds'], [420, 110, 430, 160])
        door = self.json_q('show', 'door.shop')[0]
        self.assertEqual([round(v) for v in door['bounds']], [303, 88, 313, 112])   # turned a quarter
        self.run_q('show', 'nope', code=2)

    def test_at(self):
        rows = self.json_q('at', 220, 140, '--r', 12)
        self.assertEqual(rows[0]['id'], 'floor-1')
        self.assertTrue(rows[0]['inside'])
        hole = self.json_q('at', 220, 170, '--r', 1)              # in the hole: floor-1 is 20 px away
        self.assertEqual(hole, [])
        near = self.json_q('at', 103, 200, '--r', 4)
        self.assertEqual([(r['id'], r['distance']) for r in near if r['id'].startswith('wall')], [('wall-1', 3)])

    def test_floor(self):
        out = self.run_q('floor', 'L0')
        self.assertTrue(out.startswith('MULTIPOLYGON') or out.startswith('POLYGON'))
        g = self.json_q('floor', 'L0')
        self.assertAlmostEqual(g['properties']['area_px2'], 400 * 200 - 40 * 40 + 2 * 40)
        self.assertEqual(self.json_q('floor', 'floor-L1')['properties']['area_px2'], 80 * 60)
        self.assertEqual(self.json_q('floor', 'rooms')['properties']['area_px2'], 200 * 150)
        self.assertGreater(self.json_q('floor', 'all')['properties']['area_px2'], 80000)
        self.run_q('floor', 'roof', code=2)

    def test_map_units_read_in_px(self):
        r = self.json_q('show', '-f', 'map.svg', 'wall-1')[0]
        self.assertEqual(r['coords'], [[[100, 300], [100, 100], [300, 100]]])
        self.assertEqual((r['layer'], r['group']), ('walls', 'walls.gen.L0'))

    def test_from_the_repository(self):
        """In the repository a file is given with -f; without one it says so."""
        Q.HERE = os.path.join(REPO, 'tools', 'mapgen', 'agent')
        self.run_q('list', code=2)
        self.assertIn('-f', self.err)
        rows = self.json_q('list', '-f', self.path('drawing.svg'), '--box', 90, 180, 110, 200)
        self.assertIn('wall-1', {r['id'] for r in rows})


class GeojsonUnitsTests(Folder):
    def test_a_sandbox_file_in_map_units_is_scaled(self):
        """The surveyor's sandbox holds walkable.geojson in map units (2026-12-21): read as such, MANIFEST or not."""
        R = Q.extension('svgreach')
        for units, side in (('map units (512 space, y south)', 40.0), ('px', 10.0)):
            with open(self.path('walkable.geojson'), 'w') as fh:
                json.dump({'type': 'FeatureCollection', 'units': units, 'features': [
                    {'type': 'Feature', 'properties': {'kind': 'walkable'},
                     'geometry': {'type': 'Polygon', 'coordinates': [[[0, 0], [10, 0], [10, 10], [0, 10], [0, 0]]]}}]},
                          fh)
            g = R.read_geojson(self.path('walkable.geojson'))[0][1]
            self.assertEqual(g.bounds[2], side, units)


class EditTests(Folder):
    def setUp(self):
        super().setUp()
        shutil.copyfile(self.path('drawing.svg'), self.path('out', 'drawing.svg'))

    def text(self, *p):
        with open(self.path(*p)) as fh:
            return fh.read()

    def test_rm_set_add(self):
        os.link(self.path('drawing.svg'), self.path('out', 'linked.svg'))   # a hardlinked placed copy
        self.run_q('rm', 'wall-5', 'wall-6')
        self.run_q('set', 'wall-1', 'points=100,300 100,100 302,100', 'data-name=west')
        self.run_q('add', 'market', '<polyline id="wall-10" class="rm-s-wall_built" points="1,1 2,2"/>',
                   '--after', 'wall-4')
        self.run_q('add', 'room-5', '<line id="wall-11" class="rm-s-wall_built" x1="0" y1="0" x2="5" y2="0"/>')
        t = self.text('out', 'drawing.svg')
        self.assertNotIn('wall-5', t)
        self.assertNotIn('wall-6', t)
        self.assertIn('id="wall-1" class="rm-s-wall_built" points="100,300 100,100 302,100" data-name="west"', t)
        self.assertIn('points="500,300 300,300"/>\n  <polyline id="wall-4" class="rm-s-wall_built" points="296,300 '
                      '100,300"/>\n  <polyline id="wall-10"', t)
        self.assertIn('<line id="wall-11" class="rm-s-wall_built" x1="0" y1="0" x2="5" y2="0"/>\n</g>', t)
        self.assertNotIn('xmlns="http://www.w3.org/2000/svg" id=', t)
        self.assertEqual(self.text('drawing.svg'), DRAWING)                   # the placed file and its link: untouched
        self.assertEqual(self.text('out', 'linked.svg'), DRAWING)
        self.run_q('set', 'wall-1', 'data-name=')
        self.assertNotIn('data-name="west"', self.text('out', 'drawing.svg'))

    def test_finish_runs_the_checks_verdicts_first(self):
        """Run fixes 3: lint, drops on every layer, reach and doors in one go, offered; a report that blocks nothing.
        The tools sit flat beside the height map as in a sandbox, so finish's own measure.py runs the drops."""
        for name, src in sandbox.COMMON_DOCS:
            shutil.copyfile(os.path.join(REPO, src), self.path(name))
        arr = np.zeros((512, 512, 4), np.uint8)
        arr[..., 0], arr[..., 3] = 51, 255                              # floor at 2.0 everywhere (0 to 10 yalm)
        arr[256:, :, 0] = 0                                             # and a drop to 0.0 across the middle
        from PIL import Image
        Image.fromarray(arr).save(self.path('heightmap.L0.webp'), lossless=True)
        with open(self.path('heightmap.L0.json'), 'w') as fh:
            json.dump({'size': [512, 512], 'tiles': None, 'height': {'min': 0.0, 'max': 10.0}}, fh)
        with open(self.path('frame.json'), 'w') as fh:
            json.dump({'map': '900', 'px_per_yalm': 3.2, 'size': 2048, 'units': 'px',
                       'params': {'climb': 1.0, 'agent_height': 2.0, 'theme_kind': 'town'}}, fh)
        r = subprocess.run([sys.executable, self.path('svgq.py'), 'finish', '-f', 'drawing.svg'], cwd=self.dir,
                           capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(r.returncode, 0, r.stderr)
        out = r.stdout.splitlines()
        self.assertRegex(out[0], r'^finish: (NOT OK, \d+ of \d+ checks to look at|OK: all \d+ checks clear)$')
        verdicts = [x.strip() for x in out[1:out.index('')]]
        self.assertEqual([v.split(':')[0] for v in verdicts], ['lint', 'reach', 'doors', 'drops'])
        self.assertTrue(verdicts[3].startswith('drops: NOT OK, '), verdicts[3])   # it ran and found the drop (B1)
        self.assertIn('== lint ==', out)
        self.assertIn('== doors ==', out)

    def test_add_refuses_what_compose_refuses(self):
        """Run fixes 3 (244, 236): ids and layers compose would refuse are refused when added, not at the compose."""
        for xml in ('<path id="floor-street" class="rm-f-floor_built" d="M0,0 L9,0 L9,9 Z"/>',
                    '<path id="floor-g3" class="rm-f-floor_built" d="M0,0 L9,0 L9,9 Z"/>',
                    '<path id="floor-30" class="rm-f-floor_built" data-layer="street" d="M0,0 L9,0 L9,9 Z"/>',
                    '<path id="ledge-33" class="rm-s-slope" d="M0,0 L9,9"/>',
                    '<path id="ledge-34" class="rm-s-wall" data-layer="slopes" d="M0,0 L9,9"/>',
                    '<g id="wall-31"><path id="wall-32" class="rm-s-wall_built" d="M0,0 L9,9"/></g>'):
            self.run_q('add', 'market', xml, code=2)
            self.assertIn('compose would refuse it', self.err, xml)
        self.run_q('add', 'market', '<path id="floor-30" class="rm-f-floor_built" data-layer="floor-L1" d="M0,0 L9,0 L9,9 Z"/>')
        self.run_q('add', 'market', '<path id="ledge-33" class="rm-s-slope" data-layer="slopes" d="M0,0 L9,9"/>')

    def test_rm_in_bulk_warns(self):
        """Fixes of 2026-12-20 (3): more than BULK ids no open finding names is a warning, never a refusal."""
        with open(self.path('findings.json'), 'w') as fh:
            json.dump({'findings': [{'id': 'F001', 'status': 'open', 'ids': ['wall-1', 'wall-2']},
                                    {'id': 'F002', 'status': 'fixed', 'ids': ['wall-3']}]}, fh)
        got = json.loads(self.run_q('rm', 'wall-1', 'wall-2', 'wall-3', 'wall-4', '--json'))
        self.assertNotIn('warning', got)
        got = json.loads(self.run_q('rm', 'wall-5', 'wall-6', 'wall-7', 'wall-8', 'wall-9', 'wall-word', '--json'))
        self.assertEqual(got['removed'], ['wall-5', 'wall-6', 'wall-7', 'wall-8', 'wall-9', 'wall-word'])
        self.assertIn('6 of them named in no open finding', got['warning'])
        shutil.copyfile(self.path('drawing.svg'), self.path('out', 'drawing.svg'))
        self.assertTrue(self.run_q('rm', 'wall-5', 'wall-6', 'wall-7', 'wall-8', 'wall-9', 'wall-word')
                        .startswith('WARNING: '), 'first, so no head or tail hides it')
        self.assertNotIn('wall-9', self.text('out', 'drawing.svg'))           # removed all the same

    def test_wrong_ids_and_values_write_nothing(self):
        before = self.text('out', 'drawing.svg')
        self.run_q('rm', 'wall-5', 'wall-99', code=2)
        self.run_q('set', 'wall-99', 'points=1,1 2,2', code=2)
        self.run_q('set', 'wall-1', 'points=1,1 2', code=2)
        self.run_q('set', 'floor-1', 'd=M0,0 X', code=2)
        self.run_q('set', 'wall-1', 'id=wall-2', code=2)
        self.run_q('add', 'nowhere', '<line id="x"/>', code=2)
        self.run_q('add', 'market', '<line id="wall-2"/>', code=2)
        self.run_q('add', 'market', '<line', code=2)
        self.assertEqual(self.text('out', 'drawing.svg'), before)

    def test_only_out_files(self):
        self.run_q('rm', '-f', 'drawing.svg', 'wall-5', code=2)
        self.assertIn('not in an out/ folder', self.err)
        self.assertEqual(self.text('drawing.svg'), DRAWING)
        os.remove(self.path('out', 'drawing.svg'))
        self.run_q('rm', 'wall-5', code=2)                                    # nothing in out/ yet
        self.assertIn('copy drawing.svg into out/', self.err)
        with open(self.path('MANIFEST.txt'), 'w') as fh:
            fh.write('# role: decorator\n')
        shutil.copyfile(self.path('decor.svg'), self.path('out', 'decor.svg'))
        self.run_q('rm', 'flight.east')                                       # the decorator's own file
        self.assertNotIn('flight.east', self.text('out', 'decor.svg'))
        shutil.copyfile(self.path('map.svg'), self.path('out', 'map.svg'))
        self.run_q('rm', '-f', 'out/map.svg', 'wall-1', code=2)               # not in px
        self.assertIn('not in px', self.err)

    def test_diff(self):
        self.run_q('rm', 'wall-5')
        self.run_q('set', 'wall-1', 'points=100,300 100,100 310,100')
        self.run_q('add', 'market', '<polyline id="wall-12" class="rm-s-wall_built" points="1,1 2,2"/>')
        r = self.json_q('diff')[0]
        self.assertEqual((r['old'], r['new']), ('drawing.svg', 'out/drawing.svg'))
        self.assertEqual([x['id'] for x in r['added']], ['wall-12'])
        self.assertEqual([(x['id'], x['bounds']) for x in r['removed']], [('wall-5', [400, 200, 400, 250])])
        ch = r['changed'][0]
        self.assertEqual(ch['id'], 'wall-1')
        self.assertEqual(ch['changes'][0]['moved_px'], 10)
        text = self.run_q('diff', 'drawing.svg', 'out/drawing.svg')
        self.assertIn('1 added, 1 removed, 1 changed', text)
        self.run_q('diff', 'drawing.svg', code=2)

    def test_diff_labels_and_previous(self):
        """Without out/ copies, previous/ (what the last review saw) against the placed file."""
        os.remove(self.path('out', 'drawing.svg'))
        os.makedirs(self.path('previous'))
        shutil.copyfile(self.path('drawing.svg'), self.path('previous', 'drawing.svg'))
        new = json.loads(json.dumps(LABELS))
        new['labels'][0]['label']['offset'] = [0, 10]
        new['labels'].pop()
        with open(self.path('previous', 'labels.json'), 'w') as fh:
            json.dump(LABELS, fh)
        with open(self.path('labels.json'), 'w') as fh:
            json.dump(new, fh)
        rs = self.json_q('diff')
        self.assertEqual([(r['old'], r['new']) for r in rs], [('previous/drawing.svg', 'drawing.svg'),
                                                              ('previous/labels.json', 'labels.json')])
        self.assertEqual((rs[1]['removed'], rs[1]['changed']), (['place.across'], [{'id': 'place.market',
                                                                                     'keys': ['label']}]))


class LintTests(Folder):
    def test_findings(self):
        found = self.json_q('lint')
        kinds = {(f['kind'], tuple(f['ids'])) for f in found}
        self.assertIn(('gap', ('wall-3', 'wall-4')), kinds)                   # 4 px apart: they nearly meet
        self.assertIn(('loose end', ('wall-5',)), kinds)                      # both ends free on the floor
        self.assertIn(('stub', ('wall-6',)), kinds)
        self.assertIn(('sliver', ('floor-3',)), kinds)
        names = {i for f in found for i in f['ids']}
        self.assertNotIn('wall-1', names)                                     # joined
        self.assertNotIn('wall-8', names)                                     # an opening of 20 px: a door
        self.assertNotIn('wall-7', names)                                     # walls-hidden: only with --hidden
        loose = [f for f in found if f['kind'] == 'loose end' and f['ids'] == ['wall-5']]
        self.assertEqual(sorted(tuple(f['at']) for f in loose), [(400, 200), (400, 250)])
        self.assertEqual(sum(1 for f in found if f['kind'] == 'gap'), 1)    # one finding for the pair
        self.assertNotIn(('loose end', ('wall-6',)), kinds)                  # a stub is a stub
        self.assertIn('wall-7', {i for f in self.json_q('lint', '--hidden') for i in f['ids']})

    def test_excused_near_an_exit(self):
        with open(self.path('exits.json'), 'w') as fh:
            json.dump({'exits': [{'id': 'exit.zone_line:z1', 'anchor': {'map': [400, 205]}}]}, fh)
        loose = [tuple(f['at']) for f in self.json_q('lint') if f['kind'] == 'loose end' and f['ids'] == ['wall-5']]
        self.assertEqual(loose, [(400, 250)])
        self.assertIn('1 gap', self.run_q('lint'))


class LabelTests(Folder):
    def test_an_exit_has_the_second_line_of_exits_json(self):
        """compose writes it (E-04), so the label is as high as it will be. An arrow alone, a label without a text, has none."""
        name = lambda i, text, **more: {'id': f'exit.zone_line:{i}', 'type': 'exit', 'anchor': {'map': [400, 600]}, 'label': {'text': text, **more}}
        with open(self.path('exits.json'), 'w') as fh:
            json.dump({'units': 'px', 'exits': [name(i, 'Tower', sub='Map #2') for i in ('z1', 'z2')]}, fh)
        with open(self.path('labels.json'), 'w') as fh:
            json.dump({'units': 'px', 'labels': [name('z1', 'Tower'), name('z2', ''), name('z3', 'Tower')]}, fh)
        labels = Q.read_labels(self.path('labels.json'))
        self.assertEqual([lab['label'].get('sub') for lab in labels], ['Map #2', None, None])
        high = lambda lab: (lambda b: b[3] - b[1])(Q.label_layout(lab)['box'])
        self.assertGreater(high(labels[0]), high(labels[2]))

    def test_boxes_match_compose(self):
        """svgq lays a label out as draw.label_layout does, at 4 px a map unit, for every type, alignment and wrap."""
        tokens = json.load(open(os.path.join(REPO, 'assets', 'style', 'tokens.json')))
        self.assertEqual({k: v['size_px'] for k, v in tokens['labels'].items() if k != 'note'},
                         {k: v[0] for k, v in Q.LABEL_SIZE.items()})
        self.assertEqual({k: v.get('sub_size_px') for k, v in tokens['labels'].items() if k != 'note'},
                         {k: v[1] for k, v in Q.LABEL_SIZE.items()})
        self.assertEqual(Q.TYPE_CLASS, draw.TYPE_CLASS)
        self.assertEqual(Q.STYLE_CLASS, {k: v[0] for k, v in draw.STYLE_CLASS.items()})
        self.assertEqual((Q.GLYPH_EM, Q.LEVEL_EM, Q.STRINGS), (draw.GLYPH_EM, draw.LEVEL_EM, draw.STRINGS))
        frame = {'zone': 1, 'remapster_map': 1}
        cases = []
        for t in ('place', 'building', 'region', 'door', 'water_name', 'sea', 'exit'):
            for align in ('left', 'center', 'right'):
                for valign in ('top', 'middle', 'bottom'):
                    cases.append({'type': t, 'anchor': {'map': [400, 600]}, 'label': {
                        'text': 'The Long Name of\nA Place', 'offset': [12, -20], 'align': align, 'valign': valign,
                        'wrap': 160, 'sub': 'below' if t == 'exit' else None, 'rotate': 15 if align == 'left' else None}})
        cases += [{'type': 'exit', 'anchor': {'map': [400, 600]}, 'label': {'text': 'Tower', 'offset': [9, dy], 'valign': 'middle', 'sub': 'Map #2'}}
                  for dy in (-90, 0, 90)]
        cases.append({'type': 'exit', 'style': 'label.exit.city', 'anchor': {'map': [80, 80]},
                      'label': {'text': {'key': 'map.link', 'args': {'n': 2}}}})
        cases += [{**cases[k], 'look': {'size': size}} for k in (0, 45, 54) for size in (1.5, 9, 'big')]
        self.assertEqual(Q.LOOK_SIZE, draw.LOOK['size'])
        for lab in cases:
            mu = json.loads(json.dumps(lab))
            mu['anchor']['map'] = [v / 4 for v in mu['anchor']['map']]
            mu['label']['offset'] = [v / 4 for v in mu['label'].get('offset', [0, 0])]
            if mu['label'].get('wrap'):
                mu['label']['wrap'] /= 4
            theirs = draw.label_box(mu, frame, tokens, lambda z: '')
            ours = Q.label_shape(Q.label_layout(lab))
            np.testing.assert_allclose(np.array(ours.exterior.coords), np.array(theirs.exterior.coords) * 4,
                                       atol=1e-6, err_msg=json.dumps(lab))
        exit_ = {'type': 'exit', 'anchor': {'map': [0, 0]}, 'label': {'text': {'key': 'zone.name', 'args': {'zone': 2}}}}
        self.assertEqual(Q.label_layout(exit_)['lines'], ["Carpenters' Landing"])     # corrected (zone_names.json)
        root, names = Q.repo_root, dict(Q._NAMES)
        try:                                       # a sandbox: no repository, so the exit's text is unknown
            Q.repo_root, Q._NAMES = (lambda: None), {}
            self.assertIsNone(Q.label_layout(exit_))
        finally:
            Q.repo_root, Q._NAMES = root, names

    def test_labels(self):
        rows = {r['id']: r for r in self.json_q('labels')}
        self.assertTrue(rows['place.market']['ok'])
        self.assertEqual(rows['place.market']['walls'], [])
        across = rows['place.across']                                         # on the wall at y 300 and the line
        self.assertFalse(across['ok'])                                        # y = 320 between rows 2 and 3
        self.assertEqual(across['gridlines'], [{'y': 320, 'where': 'the line between rows 2 and 3'}])
        self.assertIn('wall-word', across['walls'])
        gems = rows['shop.gems']
        self.assertEqual(gems['gridlines'], [])
        self.assertEqual(gems['outlines'], ['floor-4'])                       # starts in the room, crosses its edge
        self.assertFalse(gems['ok'])                                          # a room outline fails it (230's F004)
        self.assertIn('touches the room outline floor-4', self.run_q('labels', '--label', 'shop.gems'))
        text = self.run_q('labels', '--label', 'place.across')
        self.assertIn('grid line y=320 (the line between rows 2 and 3) runs through it', text)
        self.assertIn('0 of 1 labels', text)
        self.run_q('labels', '--label', 'nope', code=2)

    def test_labels_that_moved_since_the_map_was_drawn_anew(self):
        """Akaden, 2026-12-25: a line that lists them; it changes no verdict."""
        before = self.run_q('labels')
        self.assertNotIn('moved', before)
        old = json.loads(json.dumps(LABELS))
        market, gems, across = old['labels']
        market['anchor']['map'][0] -= 23                                        # not far enough
        gems.update(id='gems', label={**gems['label'], 'text': 'Gems\nby Kshama', 'offset': [60, 0]})       # another id, on two lines
        gems['anchor']['map'][1] += 100
        across['anchor']['map'][0] += 24
        far = {**across, 'id': 'place.far', 'anchor': {'map': [900, 900]}}        # the same name twice: each has its own old place
        old['labels'] += [far, {'id': 'gone', 'type': 'place', 'anchor': {'map': [9, 9]}, 'label': {'text': 'Gone'}}]
        with open(self.path('labels.before.json'), 'w') as fh:
            json.dump(old, fh)
        lines = self.run_q('labels').splitlines()
        self.assertEqual([lines[0], *lines[2:]], before.splitlines())
        self.assertIn('moved 24 px or more from labels.before.json', lines[1])
        self.assertIn('place.across 24 px, from 324,', lines[1])
        self.assertRegex(lines[1], r'shop\.gems 1\d\d px, from ')
        self.assertNotIn('place.market', lines[1])
        rows = {r['id']: r.get('moved') for r in self.json_q('labels', '--full')}
        self.assertEqual((rows['place.market'], rows['place.across']['px']), (None, 24))
        self.assertNotIn('shop.gems', self.run_q('labels', '--label', 'place.across'))

    def test_an_exit_whose_text_only_mapgen_knows_moved(self):
        lab = lambda x: {'id': 'exit.a', 'type': 'exit', 'anchor': {'map': [x, 80]}, 'label': {'text': {'key': 'nobody.knows'}, 'offset': [4, 0]}}
        with open(self.path('labels.before.json'), 'w') as fh:
            json.dump({'units': 'px', 'labels': [lab(80)]}, fh)
        L = Q._labels_mod()
        self.assertEqual(L.moved([lab(180)], self.path('labels.json')), [{'id': 'exit.a', 'px': 100, 'from': [84, 80], 'to': [184, 80]}])
        self.assertEqual(L.moved([lab(90)], self.path('labels.json')), [])

    def test_verdict_first_and_the_new_rules(self):
        """2026-12-21: the first line says OK or NOT OK and names each label's problems; a label 3 px or less from a wall,
        within 4 px of the frame, or over water (but a water name) is NOT OK; the text is measured letter by letter."""
        first = self.run_q('labels').splitlines()[0]
        self.assertTrue(first.startswith('labels: NOT OK, 2 of 3: '), first)
        self.assertIn('place.across grid line y=320', first)
        self.assertIn('shop.gems touches the room outline floor-4', first)
        lab = lambda x, y, t='place', text='Gate': {'id': 'x', 'type': t, 'anchor': {'map': [x, y]},
                                                     'label': {'text': text}}
        wall = Q.Doc(self.path('drawing.svg'))
        r = Q.label_rows([lab(300, 278)], [wall])[0]                          # its text 1.6 px above the wall at y 300
        lay = Q.label_layout(lab(300, 278))
        self.assertAlmostEqual(Q.text_shape(lay).bounds[2] - Q.text_shape(lay).bounds[0],
                               (0.636 + 0.486 + 0.308 + 0.388) * 36 + 2 * Q.TEXT_PAD)        # G, a, t, e in the italic
        self.assertAlmostEqual(Q.text_width('Ill', 'building', 100), 88.2)                    # not three wide letters
        self.assertAlmostEqual(Q.text_width('ab', 'sea', 100), 335.24)                      # capitals, spaced
        self.assertEqual(r['walls'], [])
        self.assertFalse(r['ok'])
        self.assertLess(r['close'][0]['px'], Q.LABEL_CLEAR)
        self.assertTrue(Q.label_rows([lab(300, 262)], [wall])[0]['ok'])        # 10 px clear
        edge = Q.label_rows([lab(80, 200)], [])[0]                             # its text past x = 68
        self.assertEqual(edge['off_frame'], ['left'])
        self.assertFalse(edge['ok'])
        sea = '<svg xmlns="http://www.w3.org/2000/svg"><g id="w"><rect id="sea" data-layer="water" x="900" y="900" ' \
              'width="300" height="300"/></g></svg>'
        with open(self.path('sea.svg'), 'w') as fh:
            fh.write(sea)
        wet = Q.Doc(self.path('sea.svg'))
        self.assertTrue(Q.label_rows([lab(1000, 1010)], [wet])[0]['over_water'])
        self.assertFalse(Q.label_rows([lab(1000, 1010, 'water_name', 'Bay')], [wet])[0]['over_water'])
        deco = ('<svg xmlns="http://www.w3.org/2000/svg"><g id="d"><path id="tree" data-layer="decorations" '
                'class="rm-s-decoration" d="M960,1400 L1040,1400"/><rect id="hall" data-layer="buildings" '
                'class="rm-f-building" x="1400" y="1400" width="400" height="200"/></g></svg>')
        with open(self.path('decor2.svg'), 'w') as fh:
            fh.write(deco)
        decor = Q.Doc(self.path('decor2.svg'))
        through = Q.label_rows([lab(1000, 1400)], [decor])[0]                  # a decoration line through the text
        self.assertFalse(through['ok'])
        self.assertEqual(through['close'][0], {'px': 0.0, 'to': 'tree'})
        self.assertTrue(Q.label_rows([lab(1600, 1500)], [decor])[0]['ok'])     # well inside a building: its edge counts

    def test_gridlines_of_a_turned_label(self):
        """Fixes of 2026-12-20, 7 (246's F016): a label turned on its side has the vertical line between two columns along
        all its letters; a horizontal line only crosses it, as the vertical ones cross every other label."""
        lab = lambda x, turn: {'id': 'dock', 'type': 'place', 'anchor': {'map': [x, 576]},
                               'label': {'text': 'Kazham', 'rotate': turn}}
        row = lambda *a: Q.label_rows([lab(*a)], [])[0]
        for turn in (-90, 90, 270):
            got = row(1213, turn)
            self.assertFalse(got['ok'])
            self.assertEqual(got['gridlines'], [{'x': 1216, 'where': 'the line between columns I and J'}])
            self.assertTrue(row(1190, turn)['ok'], turn)                      # over y = 576, clear of x = 1216
        self.assertFalse(row(1213, 0)['ok'])
        self.assertEqual(row(1213, 180)['gridlines'], [{'y': 576, 'where': 'the line between rows 4 and 5'}])
        # the same when a place is looked for
        found = Q.spots((30, 100), (1216, 576), [], upright=True)
        self.assertLess(found[0]['distance'], 20)
        for s in found:
            self.assertEqual(Q.grid_lines(s['box'][0], s['box'][2], True), [])

    def test_gridlines_of_a_seas_name(self):
        """N-14: the lines of a sea's name stand half a cell apart, so grid lines may run between them, never through one."""
        row = lambda y, t='Sea\nof\nReeds': Q.label_rows([{'id': 'sea', 'type': 'sea', 'anchor': {'map': [1000, y]}, 'label': {'text': t}}], [])[0]
        self.assertTrue(row(1056)['ok'])                                      # y = 1088 runs between two of the three lines
        self.assertEqual([g['y'] for g in row(1024)['gridlines']], [960, 1088])
        self.assertTrue(row(1024, 'Reed\nBay')['ok'])
        self.assertEqual([g['y'] for g in row(1056, 'Reed\nBay')['gridlines']], [1088])

    def test_leaders_are_level(self):
        """245's F021: from a bend at the text's own height the leader runs level; a step or a slight slant is told."""
        frame, tokens = {'zone': 1, 'remapster_map': 1}, json.load(open(os.path.join(REPO, 'assets', 'style', 'tokens.json')))
        for dy in (0, 1.7, -3, 40):
            lab = {'id': 'a', 'type': 'building', 'anchor': {'map': [400, 800]},
                   'label': {'text': 'Inn', 'offset': [200, -100], 'align': 'left'},
                   'leader': {'points': [[40, -100 + dy]], 'shape': 'straight'}}
            line = Q.leader_line(lab, Q.label_layout(lab))
            end, bend = line.coords[-1], line.coords[-2]
            self.assertEqual(end[1] == bend[1], dy != 40, dy)
            self.assertLess(abs(end[1] - 700), 10)
            mu = json.loads(json.dumps(lab))
            for o, k in ((mu['anchor'], 'map'), (mu['label'], 'offset')):
                o[k] = [v / 4 for v in o[k]]
            mu['leader']['points'] = [[v / 4 for v in mu['leader']['points'][0]]]
            d = draw.leader_svg(mu, draw.label_layout(mu, frame, tokens, lambda z: ''))          # as compose draws it
            self.assertIn(f'L{end[0] / 4:.2f},{end[1] / 4:.2f}"', d)
        from shapely.geometry import LineString
        self.assertEqual(Q.kinks(LineString([(0, 0), (50, 50), (150, 50)])), [])
        self.assertEqual(Q.kinks(LineString([(0, 0), (50, 80), (50, 81.7), (150, 81.7)])),
                         ['steps 1.7 px at a bend (50,80 to 50,81.7)'])
        self.assertEqual(Q.kinks(LineString([(1280, 856), (1393, 858.7)])), ['is 2.7 px off level (1280,856 to 1393,858.7)'])
        self.assertEqual(Q.kinks(LineString([(10, 0), (12, 100)])), ['is 2.0 px off upright (10,0 to 12,100)'])
        self.assertEqual(Q.kinks(LineString([(0, 0), (100, 8)])), [])          # a slant, meant as one

    def test_labelspot(self):
        out = self.json_q('labelspot', '--label', 'place.across', '-n', 3)
        self.assertEqual(len(out['spots']), 3)
        lab = next(x for x in LABELS['labels'] if x['id'] == 'place.across')
        blocked = [g for _, _, g in Q.obstacles([Q.Doc(self.path('drawing.svg')), Q.Doc(self.path('decor.svg'))])]
        for s in out['spots']:
            moved = json.loads(json.dumps(lab))
            moved['label']['offset'] = s['offset']
            b = Q.text_shape(Q.label_layout(moved)).bounds                    # the offset puts it there, as labels
            np.testing.assert_allclose(b, s['box'], atol=0.11)                 # measures it
            self.assertEqual(Q.grid_lines(b[1], b[3]), [])
            self.assertFalse(any(box(*b).buffer(Q.LABEL_CLEAR).intersects(g) for g in blocked))
        ds = [s['distance'] for s in out['spots']]
        self.assertEqual(ds, sorted(ds))
        inside = self.json_q('labelspot', '--text', 'Gems', '--type', 'building', '--within', 'floor-4')
        for s in inside['spots']:
            self.assertTrue(box(700, 100, 900, 250).contains(box(*s['box'])))
        self.assertTrue(self.json_q('labelspot', '--size', 60, 20, '--area', 120, 200, 380, 290)['spots'])
        self.assertIn('none within', self.run_q('labelspot', '--size', 900, 20, '--at', 300, 200, '--radius', 20))
        self.run_q('labelspot', '--label', 'nope', code=2)


# ---- traced lines (svgtraced.py) -----------------------------------------------------------------------------------------

def traced_walls():
    """walls.svg as the tracer writes it: three lines on L0, one on L1."""
    from tools.mapgen.geolines import clean, walls

    def ln(*pts, h=0.0):
        return clean.Line([(x, y, h) for x, y in pts])
    return walls.svg([('L0', [ln((100, 100), (100, 300)), ln((500, 100), (500, 300), h=1.5),
                              ln((700, 700), (800, 700), (800, 800))]),
                      ('L1', [ln((300, 120), (380, 120), h=6.0)])])


class TracedTests(Folder):
    def setUp(self):
        super().setUp()
        shutil.copyfile(self.path('drawing.svg'), self.path('out', 'drawing.svg'))
        with open(self.path('walls.svg'), 'w') as fh:
            fh.write(traced_walls())
        rows = self.json_q('traced', 'list')['lines']
        self.ids = {tuple(r['bounds'][:2]): r['id'] for r in rows}
        self.a, self.b, self.c, self.d = (self.ids[k] for k in ((100, 100), (500, 100), (700, 700), (300, 120)))

    def status(self):
        return {r['id']: r['status'] for r in self.json_q('traced', 'list')['lines']}

    def test_list_before_anything_is_copied(self):
        out = self.json_q('traced', 'list')
        self.assertEqual(set(self.status().values()), {'unused'})
        self.assertEqual(out['totals'], {'unused': {'lines': 4, 'px': 680.0}})
        r = next(r for r in out['lines'] if r['id'] == self.b)
        self.assertEqual((r['layer'], r['h'], r['length']), ('L0', 1.5, 200.0))
        self.assertEqual([r['id'] for r in self.json_q('traced', 'list', '--trim', 'L1')['lines']], [self.d])
        self.assertEqual([r['id'] for r in self.json_q('traced', 'list', '--box', 650, 650, 720, 720)['lines']],
                         [self.c])

    def test_a_line_two_layers_have_is_on_both(self):
        path = self.path('walls.svg')
        with open(path) as fh:
            text = fh.read()
        with open(path, 'w') as fh:
            fh.write(text.replace('data-trace="L1" ', 'data-trace="L1" data-also="L0 L2" '))
        self.assertIn(self.d, [r['id'] for r in self.json_q('traced', 'list', '--trim', 'L0')['lines']])
        self.assertEqual([r['id'] for r in self.json_q('traced', 'list', '--trim', 'L2')['lines']], [self.d])
        out = self.json_q('traced', 'copy', self.d, '--area', 'market', '--trim', 'L0')
        self.assertEqual((out['added'], out['other_layer']), ([self.d], []))

    def test_lines_under_the_floor_round_them(self):
        """2026-12-21 (243's F005, F006): list and copy name the lines more than 1.5 yalm under the floor round them,
        read in the layer's height map beside walls.svg."""
        import numpy as np
        from PIL import Image
        arr = np.zeros((512, 512, 4), np.uint8)
        arr[..., 0], arr[..., 3] = 51, 255                              # floor at 2.0 everywhere (0 to 10 yalm)
        Image.fromarray(arr).save(self.path('heightmap.L0.webp'), lossless=True)
        with open(self.path('heightmap.L0.json'), 'w') as fh:
            json.dump({'size': [512, 512], 'tiles': None, 'height': {'min': 0.0, 'max': 10.0}}, fh)
        text = self.run_q('traced', 'list', '--trim', 'L0')
        self.assertTrue(text.startswith('2 of these 3 lines lie more than 1.5 yalm under the floor round them'), text)
        self.assertIn(self.a, text.splitlines()[0])
        self.assertNotIn(self.b, text.splitlines()[0])                 # 1.5 against 2.0: not under
        out = self.json_q('traced', 'copy', self.a, self.b, '--area', 'market', '--trim', 'L0', '--dry-run')
        self.assertEqual(list(out['under_floor']), [self.a])

    def test_copy_keeps_the_ids_and_skips_what_is_there(self):
        self.assertIn('would add 1', self.run_q('traced', 'copy', '--box', 90, 90, 110, 310, '--area', 'market',
                                                '--trim', 'L0', '--dry-run'))
        self.assertEqual(self.status()[self.a], 'unused')
        added = self.json_q('traced', 'copy', '--box', 90, 90, 110, 310, '--area', 'market', '--trim', 'L0')
        self.assertEqual(added['added'], [self.a])
        out = self.json_q('traced', 'copy', self.a, self.b, self.d, '--area', 'market', '--trim', 'L0')
        self.assertEqual((out['added'], out['left_out'], out['other_layer']), ([self.b], [self.a], [self.d]))
        self.assertIn(f'on another trim than --trim, left out: {self.d} (L1)',
                      self.run_q('traced', 'copy', self.d, '--area', 'market', '--trim', 'L0', '--dry-run'))
        self.json_q('traced', 'copy', '--all', '--trim', 'L1', '--hidden', '--area', 'room-5')
        d = Q.Doc(self.path('out', 'drawing.svg'))
        el = d.by_id[self.d]
        self.assertEqual((el.get('data-layer'), el.get('data-trace'), el.get('data-h'), el.getparent().get('id')),
                         ('walls-hidden', 'L1', '6.00', 'room-5'))
        self.assertEqual(d.by_id[self.a].get('d'), 'M100,100 L100,300')
        st = self.status()
        self.assertEqual((st[self.a], st[self.b], st[self.c], st[self.d]),
                         ('as traced', 'as traced', 'unused', 'as traced'))
        self.assertEqual([r['id'] for r in self.json_q('traced', 'list', '--unused')['lines']], [self.c])
        from tools.mapgen import layout
        errs = [e for e in layout.read(self.path('out', 'drawing.svg')).errors if 'kind and a number' in e[1]]
        self.assertEqual([e[1].rsplit(': ', 1)[1] for e in errs], ['wall-word'])     # the fixture's own, not a t-id

    def test_moved_cut_ledge_joined_and_gone(self):
        self.run_q('traced', 'copy', '--all', '--area', 'market', '--trim', 'L0')
        self.run_q('set', self.a, 'd=M102,100 L102,300')                              # moved 2 px
        self.run_q('set', self.b, 'id=' + self.b.replace('wall-', 'ledge-'))         # a ledge now, not moved
        self.run_q('set', self.c, 'id=' + self.c + '.1', 'd=M700,700 L800,700')      # cut in two
        self.run_q('add', 'market', f'<path id="{self.c}.2" class="rm-s-wall_built" d="M803,703 L803,800"/>')
        self.run_q('add', 'market', f'<path id="wall-400" class="rm-s-wall_built" data-joined="{self.d}" '
                   'd="M300,120 L380,120 L380,200"/>')
        self.run_q('add', 'market', '<path id="wall-t00000.1" class="rm-s-wall_built" d="M0,0 L9,0"/>')
        st = self.status()
        self.assertEqual(st[self.a], 'moved 2 px')
        self.assertEqual(st[self.b], 'as traced')
        self.assertEqual(st[self.c], 'cut into 2, moved 3 px')
        self.assertEqual(st[self.d], 'joined into wall-400')
        out = self.json_q('traced', 'list', '--moved')
        self.assertEqual([r['id'] for r in out['lines']], [self.a, self.c])
        self.assertEqual(out['gone'], ['wall-t00000.1'])
        self.assertIn('no longer has', self.run_q('traced', 'list'))
        self.assertEqual(len(self.json_q('traced', 'list', '--used')['lines']), 4)

    def test_wrong_input(self):
        self.run_q('traced', 'copy', '--area', 'market', code=2)                        # nothing picked
        self.run_q('traced', 'copy', 'wall-tfffff', '--area', 'market', code=2)
        self.run_q('traced', 'copy', '--all', '--area', 'nowhere', code=2)
        self.run_q('traced', 'copy', '--all', '--area', 'market', '-f', 'drawing.svg', code=2)   # never a placed file
        with open(self.path('walls.svg'), 'w') as fh:
            fh.write(traced_walls().replace('wall-t', 'wall-'))
        self.assertIn('retrace', (self.run_q('traced', 'list', code=2), self.err)[1])

    def test_copy_goes_into_the_drawing_whatever_the_role(self):
        """Review of #49: the decorator's sandbox edits out/decor.svg, but traced lines go in the drawing."""
        with open(self.path('MANIFEST.txt'), 'w') as fh:
            fh.write('# role: decorator\n')
        shutil.copyfile(self.path('decor.svg'), self.path('out', 'decor.svg'))
        self.assertEqual(self.json_q('traced', 'copy', self.a, '--area', 'market')['file'],
                         'out/drawing.svg')
        os.remove(self.path('out', 'drawing.svg'))
        self.run_q('traced', 'copy', self.a, '--area', 'market', code=2)
        self.assertIn('out/drawing.svg is not there', self.err)

    def test_without_the_helper_any_arguments_get_the_message(self):
        """Review of #49: argparse refused the arguments before the promised message."""
        alone = self.path('alone')
        os.makedirs(alone)
        shutil.copyfile(os.path.join(HERE, '..', 'agent', 'svgq.py'), os.path.join(alone, 'svgq.py'))
        for args in ([], ['list'], ['copy', '--box', '1', '2', '3', '4', '--area', 'x'], ['--all'], ['-h'],
                     ['list', '--json', '-f', 'x.svg']):
            r = subprocess.run([sys.executable, os.path.join(alone, 'svgq.py'), 'traced', *args], capture_output=True,
                               text=True)
            self.assertEqual(r.returncode, 2, args)
            self.assertEqual(r.stderr.strip(), f'svgq traced: svgtraced.py is not beside {alone}: this sandbox has no '
                                               '`svgq traced`')
        r = subprocess.run([sys.executable, os.path.join(alone, 'svgq.py'), 'diff', '--traced'], capture_output=True,
                           text=True)
        self.assertEqual((r.returncode, 'svgtraced.py is not beside' in r.stderr), (2, True))

    def test_diff_traced(self):
        self.run_q('traced', 'copy', self.a, self.b, self.c, '--area', 'market')
        out = self.json_q('diff', '--traced')
        self.assertEqual(out['totals'], {'dropped': {'lines': 1, 'px': 80.0}, 'as traced': {'lines': 3, 'px': 600.0}})
        self.run_q('set', self.a, 'd=M102,100 L102,300')                              # moved 2 px
        self.run_q('set', self.b, 'id=' + self.b + '.1', 'd=M500,100 L500,180')      # cut: a 40 px door opening
        self.run_q('add', 'market', f'<path id="{self.b}.2" class="rm-s-wall_built" d="M500,220 L500,300"/>')
        self.run_q('set', self.c, 'data-joined=' + self.d, 'd=M300,120 L380,120 L700,700 L800,700 L800,800')
        out = self.json_q('diff', '--traced')
        by = {r['id']: r for r in out['lines']}
        self.assertEqual((by[self.a]['status'], by[self.a]['drawn']), ('moved 2 px', 200.0))
        self.assertEqual((by[self.b]['status'], by[self.b]['drawn'], by[self.b]['length']), ('cut into 2', 160.0, 200.0))
        self.assertEqual(by[self.d]['status'], f'joined into {self.c}')
        self.assertTrue(by[self.c]['status'].startswith('moved'))                    # the new piece between the two
        self.assertEqual({k: v['lines'] for k, v in out['totals'].items()}, {'moved': 2, 'cut': 1, 'joined': 1})
        self.assertEqual(sum(v['px'] for v in out['totals'].values()), 680.0)
        self.assertGreater(out['hand']['lines'], 0)
        text = self.run_q('diff', '--traced', 'walls.svg', 'drawing.svg')             # the placed drawing: none of them
        self.assertIn('dropped 4 (680 px, 100%)', text)
        self.assertIn('drawn by hand: ', text)
        self.run_q('diff', '--traced', 'walls.svg', code=2)

    def test_diff_traced_by_place(self):
        """2026-12-21: 239 called 198 of 264 lines dropped, 49 of them drawn under another id; 26 pieces carried the id
        of a line they do not lie on."""
        self.run_q('traced', 'copy', self.a, self.b, self.c, '--area', 'market')
        out = self.json_q('diff', '--traced')
        self.assertEqual((out['left_out'], out['by_place']['strays']), ([self.d], []))
        self.assertAlmostEqual(out['by_place']['traced_drawn'], 600 / 680, delta=0.02)
        self.run_q('set', self.a, 'id=wall-99')                                       # drawn, under an id of its own
        self.run_q('set', self.b, 'd=M500,100 L500,120 L700,120')                    # its id, mostly elsewhere
        self.run_q('set', self.c, 'd=' + self.json_q('show', self.c)[0]['attributes']['d'] + ' L300,1500')
        out = self.json_q('diff', '--traced')
        by = {r['id']: r for r in out['lines']}
        self.assertEqual((by[self.a]['status'], by[self.a]['on_map'], by[self.a]['as']), ('dropped', 1.0, ['wall-99']))
        self.assertNotIn(self.a, out['left_out'])
        self.assertIn(self.d, out['left_out'])
        self.assertEqual([x['id'] for x in out['by_place']['strays']], [self.b])
        self.assertTrue(by[self.c]['extended'])
        text = self.run_q('diff', '--traced')
        self.assertIn('dropped, but 100% of it is drawn, by wall-99', text)
        self.assertIn('(extended)', text)

    def test_a_joined_piece_on_both_its_lines_is_as_traced(self):
        self.run_q('traced', 'copy', self.a, '--area', 'market')
        with open(self.path('walls.svg')) as fh:
            text = fh.read()
        with open(self.path('walls.svg'), 'w') as fh:
            fh.write(text.replace('</g>', '<path id="wall-tabcde" data-trace="L0" d="M100,300 L100,350"/></g>', 1))
        self.run_q('set', self.a, 'data-joined=wall-tabcde', 'd=M100,100 L100,350')
        st = self.status()
        self.assertEqual((st[self.a], st['wall-tabcde']), ('as traced', f'joined into {self.a}'))

    def test_as_a_script_beside_its_helper(self):
        """svgq.py run from the repository, as the sandboxes run it, loads svgtraced.py from beside itself."""
        out = run(os.path.join(HERE, '..', 'agent', 'svgq.py'), 'traced', 'list', '--walls', self.path('walls.svg'),
                  '-f', self.path('out', 'drawing.svg'))
        self.assertIn('unused 4', out)


WALLS_246 = os.path.join(HERE, 'data', 'walls-246-part.svg')      # 62 lines of 246's trace round its H-8


def svg_of(paths):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">\n'
            '<g id="port">\n' + '\n'.join(paths) + '\n</g>\n</svg>\n')


class RetraceTests(Folder):
    """traced remap and adopt, on a part of 246's walls.svg (plan D.4, D.6)."""

    def setUp(self):
        super().setUp()
        self.T = Q.helper('svgtraced')
        self.groups = self.read(WALLS_246)
        self.put('previous/walls.svg', self.trace(self.groups))
        with open(WALLS_246) as fh:                                                  # the fixture is a trace as written
            self.assertEqual(self.ids(self.trace(self.groups)), self.ids(fh.read()))

    def read(self, path):
        from tools.mapgen.geolines import clean
        out = []
        for ln in self.T.read_walls(path)[1]:
            if not out or out[-1][0] != ln.layer:
                out.append((ln.layer, []))
            pts = np.array(ln.path.coords)
            pts = pts[:-1] if ln.closed else pts
            out[-1][1].append(clean.Line(np.c_[pts, np.zeros(len(pts))], ln.closed, ln.height))
        return out

    def trace(self, groups):
        from tools.mapgen.geolines import walls
        return walls.svg(groups)

    def ids(self, text):
        return re.findall(r'<path id="([^"]+)"', text)

    def put(self, name, text):
        os.makedirs(os.path.dirname(self.path(name)), exist_ok=True)
        with open(self.path(name), 'w') as fh:
            fh.write(text)

    def ds(self, name='out/drawing.svg'):
        return {el.get('id'): el for el in Q.Doc(self.path(name)).root.iter() if el.get('d')}

    def draw(self, **more):
        """out/drawing.svg with every old line as traced."""
        paths = re.findall(r'<path .*?/>', self.trace(self.groups))
        self.put('out/drawing.svg', svg_of(paths))

    def test_remap_after_a_perturbed_retrace(self):
        old_ids = self.ids(self.trace(self.groups))
        L0 = self.groups[0][1]
        long = [k for k, ln in enumerate(L0) if not ln.closed and ln.length() > 30]
        split = next(k for k in long if np.hypot(*np.diff(L0[k].pts[:2, :2], axis=0)[0]) > 30)
        moved, gone = [k for k in long if k != split][:2]
        self.draw()
        # in the drawing: the moved line cut in two and half of it a ledge, the split one joined into another
        a, s, g = (old_ids[k] for k in (moved, split, gone))
        keep = next(i for k, i in enumerate(old_ids) if k not in (moved, split, gone))
        self.run_q('set', a, f'id={a}.1')
        self.run_q('add', 'port', f'<path id="{a.replace("wall", "ledge")}.2" class="rm-s-wall_built" data-trace="L0" '
                   'd="M1,1 L9,9"/>')
        self.run_q('set', keep, f'data-joined={a} wall-388')
        # the retrace: one line 1 px over, one in two halves, one gone, one new, and all in another order
        from tools.mapgen.geolines import clean
        new = [clean.Line(ln.pts.copy(), ln.closed, ln.h) for ln in L0]
        new[moved].pts[:, :2] += (1, 0)
        p = new[split].pts
        mid = (p[0] + p[1]) / 2
        halves = [clean.Line([p[0], mid], h=1.0), clean.Line([mid, *p[1:]], h=1.0)]
        rest = [ln for k, ln in enumerate(new) if k not in (split, gone)] + halves
        rest += [clean.Line([(1500, 1500, 0), (1560, 1500, 0)])]
        groups = [(self.groups[0][0], rest[::-1])] + self.groups[1:]
        self.put('walls.svg', self.trace(groups))
        before = self.ds()
        dry = self.json_q('traced', 'remap', '--dry-run')
        self.assertEqual(set(self.ds()), set(before))
        r = self.json_q('traced', 'remap')
        self.assertEqual(r, dry)
        walls = {ln.id for ln in self.T.read_walls(self.path('walls.svg'))[1]}
        b = r['renamed'][f'{a}.1'].removesuffix('.1')
        self.assertIn(b, walls)
        self.assertEqual(r['renamed'], {f'{a}.1': f'{b}.1',
                                        f'{a.replace("wall", "ledge")}.2': f'{b.replace("wall", "ledge")}.2'})
        self.assertEqual(set(r['gone']), {s, g})
        self.assertGreaterEqual(len(r['gone'][s]), 2)                                  # its two halves are named
        self.assertEqual(r['kept'], len(old_ids) - 3)
        self.assertEqual(len(r['new']), 3)
        now = self.ds()
        self.assertEqual((now[s].get('data-trace-gone'), now[g].get('data-trace-gone')), ('1', '1'))
        self.assertEqual(sum(1 for el in now.values() if el.get('data-trace-gone')), 2)
        self.assertEqual(now[keep].get('data-joined'), f'{b} wall-388')
        for i, el in before.items():                                                   # no line moves
            self.assertEqual(now[r['renamed'].get(i, i)].get('d'), el.get('d'))
        listed = self.json_q('traced', 'list')
        self.assertEqual(listed['gone'], sorted([s, g]))
        # run again: nothing more to do
        shutil.copyfile(self.path('walls.svg'), self.path('previous', 'walls.svg'))
        again = self.json_q('traced', 'remap')
        self.assertTrue(again['already'])
        # the surveyor takes the change back: the lines are there again, and their ids never left
        self.put('walls.svg', self.trace(self.groups))
        back = self.json_q('traced', 'remap')
        self.assertEqual(set(back['back']), {s, g})
        self.assertEqual(set(self.ds()), set(before))
        self.assertFalse([el for el in self.ds().values() if el.get('data-trace-gone')])

    def test_the_same_trace_changes_nothing(self):
        self.draw()
        shutil.copyfile(self.path('previous', 'walls.svg'), self.path('walls.svg'))
        with open(self.path('out', 'drawing.svg'), 'rb') as fh:
            text = fh.read()
        r = self.json_q('traced', 'remap')
        self.assertTrue(r['already'])
        with open(self.path('out', 'drawing.svg'), 'rb') as fh:
            self.assertEqual(fh.read(), text)

    def test_colliding_ids_that_swap_follow_their_lines(self):
        """x2 goes by the lines' points, so a retrace can hand it to the other line: the ids follow the geometry."""
        one, two = 'M100,100 L100,300', 'M600,100 L600,300'
        wall = lambda i, d: f'<path id="{i}" data-trace="L0" data-h="1.00" d="{d}"/>'
        self.put('previous/walls.svg', svg_of([wall('wall-taaaaa', one), wall('wall-taaaaax2', two)]))
        self.put('walls.svg', svg_of([wall('wall-taaaaa', two), wall('wall-taaaaax2', one)]))
        self.put('out/drawing.svg', svg_of([wall('wall-taaaaa', one), wall('wall-taaaaax2', two)]))
        self.run_q('traced', 'remap')
        self.assertEqual({i: el.get('d') for i, el in self.ds().items()}, {'wall-taaaaax2': one, 'wall-taaaaa': two})
        # the same two files again: the ids are the new trace's already, and do not swap back
        with open(self.path('out', 'drawing.svg'), 'rb') as fh:
            text = fh.read()
        self.assertIn('already remapped', self.run_q('traced', 'remap'))
        with open(self.path('out', 'drawing.svg'), 'rb') as fh:
            self.assertEqual(fh.read(), text)
        # only the second line left, under the bare id: the first one's piece holds it, so the second keeps its own
        self.put('walls.svg', svg_of([wall('wall-taaaaa', two)]))
        self.put('out/drawing.svg', svg_of([wall('wall-taaaaa', one), wall('wall-taaaaax2', two)]))
        r = self.json_q('traced', 'remap')
        self.assertEqual(r['gone'], {'wall-taaaaa': ['wall-taaaaa (500 px away, 1 -> 1 yalm)'],
                                     'wall-taaaaax2': ['its new id wall-taaaaa is taken']})
        self.assertEqual(self.json_q('traced', 'list')['gone'], ['wall-taaaaa', 'wall-taaaaax2'])

    def test_a_line_that_changes_layer(self):
        """Matched on another layer only at its own height."""
        d = 'M100,100 L100,300'
        wall = lambda i, lay, h: f'<path id="{i}" data-trace="{lay}" data-h="{h}" d="{d}"/>'
        self.put('previous/walls.svg', svg_of([wall('wall-t00001', 'L0', '4.00')]))
        self.put('out/drawing.svg', svg_of([wall('wall-t00001', 'L0', '4.00')]))
        self.put('walls.svg', svg_of([wall('wall-t00002', 'L1', '9.00')]))
        self.assertEqual(list(self.json_q('traced', 'remap', '--dry-run')['gone']), ['wall-t00001'])
        self.put('walls.svg', svg_of([wall('wall-t00002', 'L1', '4.50')]))
        self.assertEqual(self.json_q('traced', 'remap')['renamed'], {'wall-t00001': 'wall-t00002'})
        el = self.ds()['wall-t00002']
        self.assertEqual((el.get('data-trace'), el.get('data-h')), ('L1', '4.50'))

    def test_stacked_walls_follow_their_height_not_the_layer_name(self):
        """Review of #63: a layer inserted under the others shifts their names; walls at one place on three levels."""
        d = 'M100,100 L100,300'
        wall = lambda i, lay, h: f'<path id="{i}" data-trace="{lay}" data-h="{h}" d="{d}"/>'
        old = [wall('wall-t00000', 'L0', '-1.00'), wall('wall-t00001', 'L1', '5.00')]
        self.put('previous/walls.svg', svg_of(old))
        self.put('out/drawing.svg', svg_of(old))
        self.put('walls.svg', svg_of([wall('wall-t00000', 'L0', '-6.00'), wall('wall-t00001', 'L1', '-1.00'),
                                      wall('wall-t00002', 'L2', '5.00')]))
        r = self.json_q('traced', 'remap')
        self.assertEqual(r['renamed'], {'wall-t00000': 'wall-t00001', 'wall-t00001': 'wall-t00002'})
        self.assertEqual((r['gone'], r['heights'], r['new']), ({}, {}, ['wall-t00000']))
        self.assertEqual({i: el.get('data-h') for i, el in self.ds().items()},
                         {'wall-t00001': '-1.00', 'wall-t00002': '5.00'})
        text = self.run_q('traced', 'remap')                                           # twice: nothing more
        self.assertIn('already remapped', text)
        self.assertEqual(set(self.ds()), {'wall-t00001', 'wall-t00002'})
        # nothing at its own height: it is gone, never the wall under it, and the report names that one
        self.put('previous/walls.svg', svg_of(old[1:]))
        self.put('out/drawing.svg', svg_of(old[1:]))
        self.put('walls.svg', svg_of([wall('wall-t00001', 'L1', '-1.00')]))
        r = self.json_q('traced', 'remap', '--dry-run')
        self.assertEqual((r['kept'], r['gone'], r['heights']), (0, {'wall-t00001': ['wall-t00001 (5 -> -1 yalm)']}, {}))
        self.assertIn('wall-t00001, now there: wall-t00001 (5 -> -1 yalm)', self.run_q('traced', 'remap'))
        self.assertEqual(self.json_q('traced', 'list')['gone'], ['wall-t00001'])
        # the new wall under its id leaves and the old one is back: only then does the mark go
        shutil.copyfile(self.path('walls.svg'), self.path('previous', 'walls.svg'))
        self.put('walls.svg', svg_of([wall('wall-t00001', 'L1', '-2.00')]))
        self.assertEqual(self.json_q('traced', 'remap')['back'], [])
        self.assertEqual(self.ds()['wall-t00001'].get('data-trace-gone'), '1')
        shutil.copyfile(self.path('walls.svg'), self.path('previous', 'walls.svg'))
        self.put('walls.svg', svg_of([wall('wall-t00001', 'L1', '5.10')]))
        self.assertEqual(self.json_q('traced', 'remap')['back'], ['wall-t00001'])
        el = self.ds()['wall-t00001']
        self.assertEqual((el.get('data-trace-gone'), el.get('data-h')), (None, '5.10'))

    def test_a_level_inserted_close_by_takes_no_wall(self):
        """Review of #63: at 0.5 to 1.5 yalm the layer's name won over the height, and every wall went to the new level."""
        d = 'M100,100 L100,300'
        wall = lambda i, lay, h: f'<path id="{i}" data-trace="{lay}" data-h="{h:.2f}" d="{d}"/>'
        for dh in (0.5, 1.0, 1.5):
            with self.subTest(dh=dh):
                self.put('previous/walls.svg', svg_of([wall('wall-t00001', 'L1', 5)]))
                self.put('out/drawing.svg', svg_of([wall('wall-t00001', 'L1', 5)]))
                self.put('walls.svg', svg_of([wall('wall-t00001', 'L1', 5 - dh), wall('wall-t00002', 'L2', 5)]))
                r = self.json_q('traced', 'remap')
                self.assertEqual((r['renamed'], r['heights']), ({'wall-t00001': 'wall-t00002'}, {}))

    def test_a_level_inserted_under_246_takes_none_of_its_walls(self):
        """Every wall traced again, with a copy of the whole map a level lower under the same layer names."""
        from tools.mapgen.geolines import clean
        lines = {ln.id: ln for ln in self.T.read_walls(self.path('previous', 'walls.svg'))[1]}
        for dh in (0.5, 1.0, 1.5, 2.5, 6.0):
            with self.subTest(dh=dh):
                low = [(n, [clean.Line(ln.pts, ln.closed, ln.h - dh) for ln in ls]) for n, ls in self.groups]
                self.put('walls.svg', self.trace(low + [(f'{n}-up', ls) for n, ls in self.groups]))
                new = {ln.id: ln for ln in self.T.read_walls(self.path('walls.svg'))[1]}
                self.draw()
                r = self.json_q('traced', 'remap')
                self.assertEqual((r['kept'], len(r['renamed']), r['gone'], r['heights']), (0, len(lines), {}, {}))
                self.assertEqual({new[b].height for a, b in r['renamed'].items() if new[b].height != lines[a].height},
                                 set())

    def test_a_height_change_is_reported_and_data_h_follows(self):
        wall = lambda h, d='M100,100 L100,300': f'<path id="wall-t00001" data-trace="L0" data-h="{h}" d="{d}"/>'
        self.put('previous/walls.svg', svg_of([wall('5.00')]))
        self.put('out/drawing.svg', svg_of([wall('5.00')]))
        self.put('walls.svg', svg_of([wall('5.10')]))
        r = self.json_q('traced', 'remap')
        self.assertEqual((r['kept'], r['heights'], self.ds()['wall-t00001'].get('data-h')), (1, {}, '5.10'))
        shutil.copyfile(self.path('walls.svg'), self.path('previous', 'walls.svg'))
        self.put('walls.svg', svg_of([wall('5.60')]))
        self.assertIn('over 0.1 yalm higher or lower than before (before -> now): wall-t00001 (5.1 -> 5.6 yalm)',
                      self.run_q('traced', 'remap'))
        self.assertEqual(self.ds()['wall-t00001'].get('data-h'), '5.60')

    def test_a_gone_line_traced_again_near_its_height_is_reported(self):
        """Review of #65: it stays gone, and the report and copy said nothing of why."""
        d = 'M100,100 L100,300'
        wall = lambda h, more='': f'<path id="wall-t00002" data-trace="L0" data-h="{h}" {more}d="{d}"/>'
        other = '<path id="wall-t00001" data-trace="L0" data-h="1.00" d="M500,100 L500,300"/>'
        piece = '<path id="wall-t00003" data-h="1.00" data-joined-gone="wall-t00002@5.00" d="M700,100 L700,300"/>'
        self.put('previous/walls.svg', svg_of([other]))
        self.put('out/drawing.svg', svg_of([wall('5.00', 'data-trace-gone="1" ')]))
        self.put('walls.svg', svg_of([other, wall('5.30')]))
        self.assertEqual(self.json_q('traced', 'remap', '--dry-run')['again'],
                         [{'id': 'wall-t00002', 'was': 5.0, 'now': 5.3}])
        self.assertIn('wall-t00002 is traced again at 5.3 (was 5), still marked gone', self.run_q('traced', 'remap'))
        self.assertEqual(self.ds()['wall-t00002'].get('data-trace-gone'), '1')
        text = self.run_q('traced', 'copy', 'wall-t00002', '--area', 'port')
        self.assertIn('wall-t00002, still the id of wall-t00002 (marked data-trace-gone, not on this line). Delete (svgq '
                      'rm wall-t00002) or rename (svgq set wall-t00002 id=NEW) first', text)
        self.assertNotIn('unused', text)
        self.assertEqual(self.json_q('traced', 'copy', '--all', '--area', 'port', '--dry-run')['id_held'], ['wall-t00002'])
        self.run_q('rm', 'wall-t00002')
        self.assertEqual(self.json_q('traced', 'copy', 'wall-t00002', '--area', 'port')['added'], ['wall-t00002'])
        for h, told in (('7.50', False), ('5.10', False), ('3.00', True)):     # another level, back, near
            with self.subTest(h=h):
                self.put('out/drawing.svg', svg_of([wall('5.00', 'data-trace-gone="1" '), piece]))
                self.put('walls.svg', svg_of([wall(h)]))
                text = self.run_q('traced', 'remap', '--dry-run')
                self.assertEqual('still marked gone' in text, told)
        self.put('out/drawing.svg', svg_of([piece]))
        self.put('walls.svg', svg_of([other, wall('5.30')]))
        self.assertIn('wall-t00002 is traced again at 5.3 (was 5), still in data-joined-gone of wall-t00003',
                      self.run_q('traced', 'remap'))

    def test_copy_leaves_out_what_a_live_piece_joined(self):
        """Review of #65: --all drew the joined walls again on top of the joined piece."""
        wall = lambda i, d, more='': f'<path id="{i}" data-trace="L0" data-h="1.00" {more}d="{d}"/>'
        one, two, three = 'M100,100 L100,200', 'M100,200 L100,300', 'M500,100 L500,300'
        self.put('walls.svg', svg_of([wall('wall-t00001', one), wall('wall-t00002', two), wall('wall-t00003', three)]))
        joint = wall('wall-9', 'M100,100 L100,300', 'data-joined="wall-t00001 wall-t00002.1" ')
        self.put('out/drawing.svg', svg_of([joint]))
        self.assertIn('part of a joined piece already, left out: wall-t00001 (joined into wall-9), wall-t00002 (joined '
                      'into wall-9)', self.run_q('traced', 'copy', '--all', '--area', 'port', '--dry-run'))
        out = self.json_q('traced', 'copy', '--all', '--area', 'port')
        self.assertEqual((out['added'], out['left_out']), (['wall-t00003'], ['wall-t00001', 'wall-t00002']))
        self.assertEqual(out['joined'], {'wall-t00001': 'wall-9', 'wall-t00002': 'wall-9'})
        self.assertEqual(self.json_q('traced', 'copy', 'wall-t00001', '--area', 'port')['added'], [])
        self.put('out/drawing.svg', svg_of([joint.replace('data-h', 'data-trace-gone="1" data-h')]))
        self.assertEqual(len(self.json_q('traced', 'copy', '--all', '--area', 'port')['added']), 3)   # not a live piece

    def blocked(self, *pieces):
        """walls.svg with wall-t00002 (traced near where it was) and wall-t00001; out/drawing.svg with the pieces."""
        wall = '<path id="wall-t0000{}" data-trace="L0" data-h="5.30" d="M{},100 L{},300"/>'
        self.put('walls.svg', svg_of([wall.format(1, 500, 500), wall.format(2, 100, 100)]))
        self.put('out/drawing.svg', svg_of(pieces))

    def agree(self, blocked):
        """traced list --unused names what copy --all adds, and the lines copy leaves out with what is in the way."""
        rows = self.json_q('traced', 'list', '--unused')['lines']
        way = {r['id']: r['old_pieces'] + r['joined_gone_in'] for r in rows if r['old_pieces'] or r['joined_gone_in']}
        out = self.json_q('traced', 'copy', '--all', '--area', 'port', '--dry-run')
        self.assertEqual([r['id'] for r in rows if r['id'] not in way], out['would_add'])
        self.assertEqual(list(way), out['id_held'] + list(out['joined_gone']))
        self.assertEqual(way, blocked)

    def test_copy_over_the_cut_pieces_or_ledge_of_a_gone_line(self):
        """Review of #67: only the exact id was looked for, so the line was drawn on top of wall-t00002.1 and .2."""
        piece = lambda i, d: f'<path id="{i}" data-trace-gone="1" data-h="5.00" d="{d}"/>'
        for old in (['wall-t00002.1', 'wall-t00002.2'], ['ledge-t00002']):
            with self.subTest(old=old):
                self.blocked(*(piece(i, f'M100,{100 + 100 * n} L100,{180 + 100 * n}') for n, i in enumerate(old)))
                self.agree({'wall-t00002': old})
                for args in (['wall-t00002'], ['--all']):
                    text = self.run_q('traced', 'copy', *args, '--area', 'port', '--dry-run')
                    self.assertIn(f'left out: wall-t00002, still the id of {", ".join(old)} (marked data-trace-gone', text)
                    self.assertIn(f'svgq rm {" ".join(old)}', text)
                    self.assertIn(f'svgq set {old[-1]} id=NEW', text)
                self.assertIn(f'(in the way: {", ".join(old)})', self.run_q('traced', 'list', '--unused'))
                self.run_q('rm', *old)
                self.agree({})
                self.assertEqual(self.json_q('traced', 'copy', 'wall-t00002', '--area', 'port')['added'], ['wall-t00002'])

    def test_copy_over_a_piece_with_the_line_in_joined_gone(self):
        """Review of #67: wall-9 is still drawn there."""
        self.blocked('<path id="wall-9" data-joined-gone="wall-t00002.1@5.00 wall-t0000a@1.00" d="M100,100 L100,400"/>')
        self.agree({'wall-t00002': ['wall-9']})
        self.assertIn('wall-9', self.ds())
        for args in (['wall-t00002'], ['--all']):
            text = self.run_q('traced', 'copy', *args, '--area', 'port', '--dry-run')
            self.assertIn('left out: wall-t00002, in data-joined-gone of wall-9, which is still drawn there. First delete '
                          'wall-9 (svgq rm wall-9)', text)
            self.assertRegex(text, r'a wall on another level \(wall-9: no height, wall-t00002: 5\.30 yalm\), take the id')
            self.assertIn('svgq set wall-9 "data-joined-gone=wall-t0000a@1.00"', text)
        self.run_q('set', 'wall-9', 'data-joined-gone=wall-t0000a@1.00')
        self.agree({})
        self.assertEqual(self.json_q('traced', 'copy', 'wall-t00002', '--area', 'port')['added'], ['wall-t00002'])

    def test_list_and_copy_agree_on_a_gone_joined_piece(self):
        """Review of #67: list counted its lines as joined, copy --all added them."""
        joint = '<path id="wall-t00007" {}data-joined="wall-t00002" d="M100,100 L100,400"/>'
        self.blocked(joint.format('data-trace-gone="1" '))
        self.agree({})
        self.assertEqual({self.status_of('wall-t00001'), self.status_of('wall-t00002')}, {'unused'})
        self.blocked(joint.format('data-trace-gone="1" '), joint.format('').replace('t00007', '9'))
        self.assertEqual(self.status_of('wall-t00002'), 'joined into wall-9')                  # the live one counts
        self.agree({})

    def test_joined_lines_follow_their_height_too(self):
        one, two = 'M100,100 L100,200', 'M100,200 L100,300'
        wall = lambda i, lay, h, d: f'<path id="{i}" data-trace="{lay}" data-h="{h}" d="{d}"/>'
        a = [wall('wall-t00001', 'L0', '1.00', one), wall('wall-t00002', 'L0', '1.00', two)]
        self.put('previous/walls.svg', svg_of(a))
        self.put('out/drawing.svg', svg_of([wall('wall-t00001', 'L0', '1.00', 'M100,100 L100,300').replace(
            'data-h', 'data-joined="wall-t00002.1 wall-7" data-h')]))
        joined = lambda: tuple(self.ds()['wall-t00001'].get(k) for k in ('data-joined', 'data-joined-gone'))
        b = [a[0], wall('wall-t00002', 'L0', '9.00', two)]                              # another wall under its id
        self.put('walls.svg', svg_of(b))
        r = self.json_q('traced', 'remap')
        self.assertEqual(r['joined_gone'], {'wall-t00001': ['wall-t00002.1']})
        self.assertEqual(joined(), ('wall-7', 'wall-t00002.1@1.00'))
        self.assertEqual(self.status_of('wall-t00002'), 'unused')
        self.put('previous/walls.svg', svg_of(b))
        self.put('walls.svg', svg_of(a))
        self.run_q('traced', 'remap')
        self.assertEqual(joined(), ('wall-7 wall-t00002.1', None))
        self.put('previous/walls.svg', svg_of(a))
        self.put('walls.svg', svg_of([a[0], wall('wall-t00002', 'L0', '0.00', two), wall('wall-t00003', 'L1', '1.00', two)]))
        self.run_q('traced', 'remap')                                                   # renamed by its height
        self.assertEqual(joined(), ('wall-7 wall-t00003.1', None))

    def status_of(self, ident):
        return {r['id']: r['status'] for r in self.json_q('traced', 'list')['lines']}[ident]

    def test_a_line_whose_middle_moves_keeps_its_id(self):
        wall = lambda d: f'<path id="wall-t00001" data-trace="L0" data-h="1.00" d="{d}"/>'
        self.put('previous/walls.svg', svg_of([wall('M100,100 L150,110 L200,100')]))
        self.put('out/drawing.svg', svg_of([wall('M100,100 L150,110 L200,100')]))
        self.put('walls.svg', svg_of([wall('M100,100 L150,90 L200,100')]))
        r = self.json_q('traced', 'remap')
        self.assertEqual((r['kept'], r['gone']), (1, {}))
        self.put('out/drawing.svg', svg_of([wall('M100,100 L150,110 L200,100')]))      # but not at another height
        self.put('walls.svg', svg_of([wall('M100,100 L150,90 L200,100').replace('1.00', '4.00')]))
        r = self.json_q('traced', 'remap')
        self.assertEqual((r['kept'], r['gone']), (0, {'wall-t00001': ['wall-t00001 (1 -> 4 yalm)']}))

    def test_the_hook_never_fails_a_refresh(self):
        hook = lambda: self.T.remap_hook(self.path('previous', 'walls.svg'), self.path('walls.svg'),
                                         self.path('out', 'drawing.svg'))
        self.put('walls.svg', self.trace(self.groups))
        self.assertEqual(hook(), [])                                                   # no drawing yet
        self.put('out/drawing.svg', svg_of(['<path id="wall-1" d="M0,0 L9,0"/>']))
        self.assertEqual(hook(), [])                                                   # nothing traced in it
        self.put('out/drawing.svg', '<svg><g>')
        self.assertIn('not remapped', hook()[0])
        self.draw()
        for error in (ValueError('bad'), IndexError('bad')):
            with mock.patch.object(self.T, 'match', side_effect=error):
                self.put('walls.svg', self.trace(self.groups[:1]))
                self.assertEqual(hook(), ['not remapped, out/drawing.svg is as it was: bad'])
        self.put('walls.svg', self.trace(self.groups).replace('data-trace-sha="', 'data-trace-sha="0'))
        self.assertEqual(hook(), [f'{len(self.ids(self.trace(self.groups)))} drawn pieces keep their traced ids, '
                                  '0 renamed, 0 on lines the retrace changed'])
        self.put('previous/walls.svg', svg_of(['<path id="wall-1" d="M0,0 L9,0"/>']))
        self.assertIn('not remapped', hook()[0])                                       # a trace from before traced ids

    def test_adopt_takes_no_line_at_another_height(self):
        line = lambda i, h, d: f'<path id="{i}" data-trace="L0" data-h="{h}" d="{d}"/>'
        d, part = 'M100,100 L100,300', 'M100,120 L100,200'
        self.put('walls.svg', svg_of([line('wall-t00001', '1.00', d), line('wall-t00002', '4.00', d)]))
        self.put('out/drawing.svg', svg_of([line('wall-1', '6.50', d), line('wall-2', '-1.50', part),
                                            line('wall-3', '4.20', d), line('wall-4', '1.00', part)]))
        out = self.json_q('traced', 'adopt')
        self.assertEqual((out['renamed'], out['left']), ({'wall-3': 'wall-t00002', 'wall-4': 'wall-t00001.1'},
                                                         ['wall-1', 'wall-2']))

    def test_adopt(self):
        walls = ['<path id="wall-t00001" data-trace="L0" d="M100,100 L100,300"/>',
                 '<path id="wall-t00002" data-trace="L0" d="M200,100 L200,300"/>',
                 '<path id="wall-t00003" data-trace="L1" d="M300,100 L300,300"/>',
                 '<path id="wall-t00004" data-trace="L1" d="M400,100 L400,300"/>']
        self.put('walls.svg', svg_of(walls))
        self.put('zones/900/0/drawing.svg', svg_of([
            '<path id="wall-1" d="M101,101 L101,299"/>',                                # all of t1, a px off
            '<path id="wall-2" d="M200,220 L200,300"/>', '<path id="ledge-3" d="M200,100 L200,180"/>',    # t2, cut
            '<path id="wall-5" d="M300,100 L300,300 L350,300"/>',                       # runs on past t3: by hand
            '<path id="wall-6" d="M399,200 L402,200"/>',                                # stands across t4
            '<path id="wall-t00004" d="M400,100 L400,300"/>', '<path id="floor-1" d="M100,100 L100,300"/>']))
        out = self.json_q('traced', 'adopt', '-f', 'zones/900/0/drawing.svg', '--dry-run')
        want = {'wall-1': 'wall-t00001', 'wall-2': 'wall-t00002.2', 'ledge-3': 'ledge-t00002.1'}
        self.assertEqual((out['renamed'], out['left']), (want, ['wall-5', 'wall-6']))
        self.assertIn('wall-1', self.ds('zones/900/0/drawing.svg'))
        self.run_q('traced', 'adopt', '-f', 'zones/900/0/drawing.svg')
        now = self.ds('zones/900/0/drawing.svg')
        self.assertEqual(set(now), {*want.values(), 'wall-5', 'wall-6', 'wall-t00004', 'floor-1'})
        self.assertEqual(now['ledge-t00002.1'].get('data-trace'), 'L0')
        self.put('placed/drawing.svg', svg_of(walls))
        self.run_q('traced', 'adopt', '-f', 'placed/drawing.svg', code=2)              # never a placed file


# ---- in the sandboxes agent-in fills -------------------------------------------------------------------------------------

def run(path, *args, code=0):
    r = subprocess.run([sys.executable, path, *map(str, args)], capture_output=True, text=True)
    assert r.returncode == code, (r.returncode, r.stdout, r.stderr)
    return r.stdout


class CartographerSandboxTests(TS.Sandbox):
    def test_placed_and_working(self):
        man = sandbox.read_manifest(self.folder)
        self.assertTrue(man['svgq.py']['blob'])
        q = self.path('svgq.py')
        run(q, 'rm', 'wall-1', code=2)                                        # no out/drawing.svg yet
        run(q, 'rm', '-f', 'drawing.svg', 'floor-1', code=2)                  # never a placed file
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(TS.PX_DRAWING)
        self.assertIn('wall-1', run(q, 'list', '--box', 70, 200, 90, 260))   # out/drawing.svg first
        self.assertFalse(os.path.exists(self.path('__pycache__')))
        shutil.copyfile(self.path('out', 'drawing.svg'), self.path('scratch', 'before.svg'))
        run(q, 'rm', 'wall-1')
        self.assertIn('removed  wall-1', run(q, 'diff', 'scratch/before.svg', 'out/drawing.svg'))
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_every_role_gets_it(self):
        for role in ('surveyor', 'cartographer', 'decorator', 'reviewer'):
            self.assertIn(('svgq.py', 'tools/mapgen/agent/svgq.py'), sandbox.ROLES[role].docs(self.repo.root), role)
        self.assertNotIn('measure.py', dict(sandbox.ROLES['surveyor'].docs(self.repo.root)))


class DecoratorTests(FX.Decorator):
    """measure.py profile in the decorator's sandbox: the street climbs east from x 440 to 520 px."""

    def measure(self, *args, code=0):
        return run(self.path('measure.py'), *args, code=code)

    def test_profile(self):
        out = self.measure('profile', 400, 200, 560, 200, '--n', 4)
        self.assertIn('5 samples', out)
        rows = json.loads(self.measure('profile', 400, 200, 560, 200, '--n', 4, '--trim', 'all', '--json'))
        hs = [r['L0'] for r in rows['samples']]
        self.assertEqual(hs[0], 0)
        self.assertAlmostEqual(hs[2], 3.0, delta=0.2)
        self.assertAlmostEqual(hs[4], 6.0, delta=0.2)
        off = json.loads(self.measure('profile', 1000, 1000, 1100, 1000, '--json'))
        self.assertIsNone(off['samples'][0]['L0'])


if __name__ == '__main__':
    unittest.main()
