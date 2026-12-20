"""SPEC 28: agent/svgq.py (the SVGs by element: list, show, at, floor, edits in out/ only, lint, diff, labels and
labelspot) and measure.py's profile and treads, alone and in the sandboxes agent-in fills."""
import contextlib
import io
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

import numpy as np
from shapely.geometry import box

from tools.mapgen import decorcheck, draw, sandbox
from tools.mapgen import drawcheck as DC
from tools.mapgen.tests import test_decorcheck as TD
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

    def test_path_parsing_matches_drawcheck(self):
        for d in ('M10,10 L50,10 L50,40 Z', 'm10 10 h40 v30 h-40 z', 'M0,0 C10,20 30,20 40,0 S70,-20 80,0',
                  'M0,0 Q10,20 20,0 T40,0', 'M0,0 A20,10 30 0 1 40,10 a5,5 0 1,0 10,0', 'M1e1,5 L.5,-3'):
            ours = [(pts, closed) for pts, closed, _ in Q.path_rings(d)]
            theirs = DC.path_rings(d)
            self.assertEqual(len(ours), len(theirs), d)
            for (p, c), (q, k) in zip(ours, theirs):
                self.assertEqual(c, k, d)
                np.testing.assert_allclose(np.array(p), np.array(q), atol=1e-9, err_msg=d)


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
    def test_boxes_match_compose(self):
        """svgq lays a label out as draw.label_layout does, at 4 px a map unit, for every type, alignment and wrap."""
        tokens = json.load(open(os.path.join(REPO, 'docs', 'style', 'tokens.json')))
        self.assertEqual({k: v['size_px'] for k, v in tokens['labels'].items() if k != 'note'},
                         {k: v[0] for k, v in Q.LABEL_SIZE.items()})
        self.assertEqual({k: v.get('sub_size_px') for k, v in tokens['labels'].items() if k != 'note'},
                         {k: v[1] for k, v in Q.LABEL_SIZE.items()})
        self.assertEqual(Q.TYPE_CLASS, draw.TYPE_CLASS)
        self.assertEqual(Q.STYLE_CLASS, {k: v[0] for k, v in draw.STYLE_CLASS.items()})
        self.assertEqual((Q.GLYPH_EM, Q.STRINGS), (draw.GLYPH_EM, draw.STRINGS))
        frame = {'zone': 1, 'remapster_map': 1}
        cases = []
        for t in ('place', 'building', 'region', 'door', 'water_name', 'exit'):
            for align in ('left', 'center', 'right'):
                for valign in ('top', 'middle', 'bottom'):
                    cases.append({'type': t, 'anchor': {'map': [400, 600]}, 'label': {
                        'text': 'The Long Name of\nA Place', 'offset': [12, -20], 'align': align, 'valign': valign,
                        'wrap': 160, 'sub': 'below' if t == 'exit' else None, 'rotate': 15 if align == 'left' else None}})
        cases.append({'type': 'exit', 'style': 'label.exit.city', 'anchor': {'map': [80, 80]},
                      'label': {'text': {'key': 'map.link', 'args': {'n': 2}}}})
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
        self.assertEqual(Q.label_layout(exit_)['lines'], ["Carpenter's Landing"])     # read from metadata/zones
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
        self.assertIn('interiors floor-4', gems['lines'])                     # starts in the room, crosses its edge
        text = self.run_q('labels', '--label', 'place.across')
        self.assertIn('grid line y=320 (the line between rows 2 and 3) runs through it', text)
        self.assertIn('0 of 1 labels', text)
        self.run_q('labels', '--label', 'nope', code=2)

    def test_labelspot(self):
        out = self.json_q('labelspot', '--label', 'place.across', '-n', 3)
        self.assertEqual(len(out['spots']), 3)
        lab = next(x for x in LABELS['labels'] if x['id'] == 'place.across')
        blocked = [g for _, _, g in Q.obstacles([Q.Doc(self.path('drawing.svg')), Q.Doc(self.path('decor.svg'))])]
        for s in out['spots']:
            moved = json.loads(json.dumps(lab))
            moved['label']['offset'] = s['offset']
            b = Q.label_layout(moved)['box']                                  # the offset puts it there
            np.testing.assert_allclose(b, s['box'], atol=0.11)
            self.assertEqual(Q.grid_lines(b[1], b[3]), [])
            self.assertFalse(any(box(*b).buffer(2).intersects(g) for g in blocked))
        ds = [s['distance'] for s in out['spots']]
        self.assertEqual(ds, sorted(ds))
        inside = self.json_q('labelspot', '--text', 'Gems', '--type', 'building', '--within', 'floor-4')
        for s in inside['spots']:
            self.assertTrue(box(700, 100, 900, 250).contains(box(*s['box'])))
        self.assertTrue(self.json_q('labelspot', '--size', 60, 20, '--area', 120, 200, 380, 290)['spots'])
        self.assertIn('none within', self.run_q('labelspot', '--size', 900, 20, '--at', 300, 200, '--radius', 20))
        self.run_q('labelspot', '--label', 'nope', code=2)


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


class DecoratorTests(TD.Decorator):
    """measure.py profile and treads in the decorator's sandbox: the street climbs east from x 440 to 520 px."""

    def measure(self, *args, code=0):
        return run(self.path('measure.py'), *args, code=code)

    def test_profile(self):
        out = self.measure('profile', 400, 200, 560, 200, '--n', 4)
        self.assertIn('5 samples', out)
        rows = json.loads(self.measure('profile', 400, 200, 560, 200, '--n', 4, '--layer', 'all', '--json'))
        hs = [r['L0'] for r in rows['samples']]
        self.assertEqual(hs[0], 0)
        self.assertAlmostEqual(hs[2], 3.0, delta=0.2)
        self.assertAlmostEqual(hs[4], 6.0, delta=0.2)
        off = json.loads(self.measure('profile', 1000, 1000, 1100, 1000, '--json'))
        self.assertIsNone(off['samples'][0]['L0'])

    def test_treads_pass_decorcheck(self):
        shutil.copyfile(self.path('decor.svg'), self.path('out', 'decor.svg'))
        r = json.loads(self.measure('treads', 400, 80, 560, 480, '--id', 'flight.east', '--json'))
        kept = [t for t in r['treads'] if not t['dropped']]
        self.assertGreaterEqual(len(kept), 6)
        for t in kept:
            self.assertEqual(t['from'][0], t['to'][0])                       # square to the climb east: upright
            self.assertGreaterEqual(t['from'][0], 440)
            self.assertLessEqual(t['from'][0], 520)
        xs = sorted(t['from'][0] for t in kept)
        self.assertEqual({round(b - a) for a, b in zip(xs, xs[1:])}, {8})
        self.assertEqual(r['uphill_deg'], 0)
        self.assertIn('<g id="flight.east" data-layer="stairs">', r['svg'])
        self.measure('treads', 400, 80, 560, 480, '--id', 'flight.east', '--into', 'out/decor.svg', code=1)  # no area
        target = sandbox.LY.areas_of(sandbox.LY.parse(self.path('out', 'decor.svg')))[0][0]
        self.measure('treads', 400, 80, 560, 480, '--id', 'flight.east', '--into', 'out/decor.svg', '--area', target,
                     '--desc', 'straight lines across the street in the texture map')
        self.measure('treads', 400, 80, 560, 480, '--id', 'flight.east', '--every', 10, '--into', 'out/decor.svg')
        with open(self.path('out', 'decor.svg')) as fh:
            self.assertEqual(fh.read().count('id="flight.east"'), 1)          # replaced where it was
        TD.write_json(self.path('out', 'labels.json'), {'units': 'px', 'labels': []})
        res = decorcheck.check(self.b, *decorcheck._paths(self.folder), self.repo.root)
        self.assertEqual([e for e in res['errors'] if e[0] in ('stairs', 'structure')], [])
        row = next(x for x in res['measures']['stairs'] if x['id'] == 'flight.east')
        self.assertEqual(row['flat_treads'], 0)
        self.measure('treads', 40, 80, 400, 480, code=1)                      # flat floor: no stairs
        self.measure('treads', 400, 80, 560, 480, '--every', 4, code=1)

    def test_curved_treads(self):
        r = json.loads(self.measure('treads', 400, 80, 560, 480, '--curved', '--json'))
        kept = [t for t in r['treads'] if not t['dropped']]
        self.assertTrue(kept)
        for t in kept:
            self.assertLessEqual(t['off_deg'], decorcheck.TREAD_ANGLE)
            self.assertGreaterEqual(t['slope'], decorcheck.FLAT_SLOPE)

    def test_constants_match_decorcheck(self):
        sys.path.insert(0, self.folder)
        try:
            m = load(self.path('measure.py'), 'measure_under_test')
        finally:
            sys.path.remove(self.folder)
        self.assertEqual((m.FLAT_SLOPE, m.TREAD_ANGLE, m.TREAD_NEAR, m.ON_FLOOR),
                         (decorcheck.FLAT_SLOPE, decorcheck.TREAD_ANGLE, decorcheck.TREAD_NEAR, decorcheck.ON_FLOOR))


if __name__ == '__main__':
    unittest.main()
