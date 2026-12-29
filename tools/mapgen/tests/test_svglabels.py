"""Tooling plan F.1 #6-11, 13 (T3): svgq's label commands in agent/svglabels.py: leaders, labelspot --rank and --all
(and the --clear 0 false clear of 235's wall-53), labels --full, label set/add/rm, room, inside, at on decor fills,
decor-vs-drawing, and exit labels' zone names."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from shapely.geometry import Point, box, shape

from tools.mapgen import layout as LY
from tools.mapgen.tests.test_svgq import Folder, Q, REPO

CSS = '<defs><style id="rm-tokens">.rm-s-wall_built{stroke:#000}</style></defs>'
SVG = '<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">'
# A street (100-900 px square) with a room (sub-area 455, drawn as floor-10, open at its door at the top), a wall
# down the street (wall-1) and one (wall-3) that a leader runs along.
DRAWING = f'''{SVG}
{CSS}
<g id="street">
  <path id="floor-1" class="rm-f-floor_built" d="M100,100 L900,100 L900,900 L100,900 Z"/>
  <polyline id="wall-1" class="rm-s-wall_built" points="500,100 500,520"/>
  <polyline id="wall-3" class="rm-s-wall_built" points="300,502 480,502"/>
</g>
<g id="room-455">
  <polyline id="floor-10" data-layer="interiors" class="rm-s-detail" points="640,600 800,600 800,800 600,800 600,600 620,600"/>
</g>
</svg>
'''
DECOR = f'''{SVG}
{CSS}
<g id="street">
  <path id="statue" data-layer="landmarks" class="rm-s-building" d="M200,200 L260,200 L260,260 L200,260 Z"/>
</g>
</svg>
'''
# The sub-area boxes are triggers at the door, not the rooms' floors.
FEATURES = {'type': 'FeatureCollection', 'units': 'px of the 2048 px map (x east, y south)', 'features': [
    {'type': 'Feature', 'properties': {'kind': 'sub_area', 'param': 455, 'rid': 'm1', 'world': [0, 0, 2],
                                       'size': [10, 4, 10]},
     'geometry': {'type': 'Polygon', 'coordinates': [[[615, 590], [645, 590], [645, 612], [615, 612], [615, 590]]]}},
    {'type': 'Feature', 'properties': {'kind': 'sub_area', 'param': 456, 'rid': 'm2', 'world': [0, 0, 8],
                                       'size': [10, 4, 10]},
     'geometry': {'type': 'Polygon', 'coordinates': [[[615, 590], [645, 590], [645, 612], [615, 612], [615, 590]]]}},
    {'type': 'Feature', 'properties': {'kind': 'door', 'rid': '_d1'},
     'geometry': {'type': 'Polygon', 'coordinates': [[[620, 596], [640, 596], [640, 604], [620, 604], [620, 596]]]}},
    {'type': 'Feature', 'properties': {'kind': 'marker', 'marker': 'shopkeeper'},
     'geometry': {'type': 'Point', 'coordinates': [700, 760]}}]}
# The baked floors: 456 sits above the inner part of 455.
WALKABLE = {'type': 'FeatureCollection', 'units': 'px', 'features': [
    {'type': 'Feature', 'properties': {'kind': 'interior', 'sub_area': 455, 'h': [0, 4], 'level': 0},
     'geometry': {'type': 'Polygon', 'coordinates': [[[610, 610], [790, 610], [790, 790], [610, 790], [610, 610]]]}},
    {'type': 'Feature', 'properties': {'kind': 'interior', 'sub_area': 456, 'h': [6, 9], 'level': 1},
     'geometry': {'type': 'Polygon', 'coordinates': [[[650, 650], [790, 650], [790, 790], [650, 790], [650, 650]]]}}]}
ROOMS = {**WALKABLE, 'units': 'px of the 2048 px map (x east, y south)'}        # as a sandbox's rooms.geojson
LABELS = {'units': 'px', 'labels': [
    # its leader runs left out of its room through the room's own outline: one line, its own
    {'id': 'shop.a', 'type': 'building', 'room': 455, 'anchor': {'map': [630, 700]},
     'label': {'text': 'Arms', 'offset': [-330, 0], 'align': 'right'}, 'leader': {'points': [], 'shape': 'straight'},
     'note': 'gamemap: x'},
    # no room: it bends left along wall-3 and crosses wall-1
    {'id': 'shop.b', 'type': 'building', 'anchor': {'map': [700, 500]},
     'label': {'text': 'Bows', 'offset': [-600, -150], 'align': 'right'},
     'leader': {'points': [[-420, 0]], 'shape': 'straight'}, 'note': 'gamemap: x'},
    # 8 px under shop.b's leader for 250 px
    {'id': 'shop.c', 'type': 'building', 'anchor': {'map': [650, 508]},
     'label': {'text': 'Cloth', 'offset': [-500, 200], 'align': 'right'},
     'leader': {'points': [[-250, 0]], 'shape': 'straight'}, 'note': 'gamemap: x'},
    # past the right of the grid frame, on an exit's label
    {'id': 'place.east', 'type': 'place', 'anchor': {'map': [1960, 1000]}, 'label': {'text': 'East End'},
     'note': 'gamemap: x'}]}
EXITS = {'units': 'px', 'exits': [
    {'id': 'exit.zone_line:z1', 'type': 'exit', 'style': 'label.exit.field', 'link': {'zone': 100},
     'anchor': {'map': [1900, 1010]}, 'label': {'text': {'key': 'zone.name', 'args': {'zone': 100}}},
     'arrow': {'angle': 0, 'gap': 20, 'length': 40}}]}


class Labels(Folder):
    """The fixture above in a sandbox-like folder (Folder: Q.HERE is the folder)."""

    def setUp(self):
        super().setUp()
        for name, text in (('drawing.svg', DRAWING), ('decor.svg', DECOR)):
            with open(self.path(name), 'w') as fh:
                fh.write(text)
        for name, doc in (('features.geojson', FEATURES), ('walkable.geojson', WALKABLE), ('labels.json', LABELS),
                          ('exits.json', EXITS)):
            with open(self.path(name), 'w') as fh:
                json.dump(doc, fh)

    def labels(self, *p):
        with open(self.path(*p)) as fh:
            return {lab['id']: lab for lab in json.load(fh)['labels']}


class LeaderTests(Labels):
    def test_crossings(self):
        rows = {r['id']: r for r in self.json_q('leaders')}
        self.assertEqual(sorted(rows), ['shop.a', 'shop.b', 'shop.c'])
        a = rows['shop.a']
        self.assertEqual(a['end']['room'], 455)
        self.assertTrue(a['end']['on_room_floor'])
        self.assertEqual(a['end']['room_outline'], ['floor-10'])
        self.assertEqual(a['end']['floor'], ['floor-1', 'floor-10'])
        self.assertEqual(a['lines_crossed'], ['floor-10'])
        self.assertEqual(a['own_outline_crossed'], ['floor-10'])
        self.assertEqual(a['end']['door']['id'], '_d1')
        self.assertEqual(a['along'], [])
        b = rows['shop.b']
        self.assertNotIn('room', {k for k, v in b['end'].items() if v is not None})      # in no room's box
        self.assertEqual(b['lines_crossed'], ['wall-1'])
        crossing = next(c for c in b['crossings'] if c['id'] == 'wall-1')
        self.assertEqual(crossing['at'], [[500, 500]])
        self.assertEqual([x['id'] for x in b['along']], ['wall-3'])
        self.assertGreater(b['along'][0]['px'], 150)
        self.assertEqual([x['id'] for x in b['beside']], ['shop.c'])
        self.assertEqual(b['leader']['bends'], 1)
        text = self.run_q('leaders', '--label', 'shop.b')
        first = text.splitlines()[0]                                                  # verdict first (2026-12-21)
        self.assertTrue(first.startswith('leaders: NOT OK, 1 of 1: shop.b '), first)
        self.assertIn('runs along wall-3', first)
        self.assertTrue(self.run_q('leaders', '--label', 'shop.a').startswith('leaders: OK'))
        self.assertIn('runs along wall-3', text)
        self.assertIn('crossing walls wall-1 at 500,500', text)
        self.assertIn('runs beside the leader of shop.c', text)
        self.assertNotIn('shop.a', text)
        self.run_q('leaders', '--label', 'nope', code=2)

    def test_room_given_or_found(self):
        """A leader ending off its room's floor says how far; with no `room` the room it is in is assumed."""
        lab = LABELS['labels'][0]
        moved = json.loads(json.dumps(LABELS))
        moved['labels'][0]['anchor']['map'] = [630, 605]                    # in the doorway
        moved['labels'][0].pop('room')
        with open(self.path('labels.json'), 'w') as fh:
            json.dump(moved, fh)
        r = self.json_q('leaders', '--label', lab['id'])[0]
        self.assertEqual((r['end']['room'], r['end'].get('room_inferred'), r['end']['on_room_floor']), (455, True, False))
        self.assertEqual(r['end']['room_floor_px'], 5)
        self.assertTrue(any('5 px off room 455' in n for n in r['notes']))


    def notes(self, at, bend=(), offset=(-300, 100), **more):
        """What `leaders` says of one label at `at`."""
        with open(self.path('labels.json'), 'w') as fh:
            json.dump({'units': 'px', 'labels': [
                {'id': 'x', 'type': 'building', 'anchor': {'map': at}, 'label': {'text': 'Arms', 'offset': offset, 'align': 'right'},
                 'leader': {'points': list(bend), 'start': 'dot'}, **more}]}, fh)
        return self.json_q('leaders')[0]['notes']

    def test_the_dot_has_room(self):
        """Close to a wall, with open ground beside it; against it; and in a place too small for more room."""
        self.assertIn('has its dot 5 px from wall-1: 48', ' '.join(self.notes([495, 300])))
        self.assertFalse([n for n in self.notes([480, 300]) if 'its dot' in n])
        self.assertFalse([n for n in self.notes([495, 300], type='exit') if 'its dot' in n])
        self.assertFalse([n for n in self.notes([495, 300], id='lift.elevator') if 'its dot' in n])
        with open(self.path('drawing.svg'), 'w') as fh:
            fh.write(DRAWING.replace('id="wall-3" class="rm-s-wall_built" points="300,502 480,502"', 'id="wall-3" class="rm-s-wall_built" points="490,100 490,520"'))
        self.assertFalse([n for n in self.notes([495, 300]) if 'its dot' in n])
        self.assertIn('has its dot 3 px from wall-1', self.notes([497, 300]))

    def test_the_dot_misses_its_building(self):
        self.assertIn('ends 6 px outside statue', self.notes([266, 230], id='building.statue'))
        self.assertFalse([n for n in self.notes([266, 230]) + self.notes([230, 230], id='statue') + self.notes([290, 230], id='statue') if 'outside' in n])

    def test_a_leader_that_hooks_into_its_own_label(self):
        self.assertIn('touches its own label, or hooks round into it', self.notes([400, 700], bend=[[-20, 100]], offset=(0, 100)))
        self.assertNotIn('touches its own label', ' '.join(self.notes([400, 700])))

    def test_own_building_and_the_waters_edge_are_free(self):
        """2026-12-21: a leader may leave its own building and cross the edges of water (239's manors over the moat)."""
        rects = lambda *r: ''.join(f'<path id="{i}" data-layer="{lay}" class="{c}" d="M{x},{y} h{w} v{h} h{-w} Z"/>'
                                   for i, lay, c, x, y, w, h in r)
        with open(self.path('decor.svg'), 'w') as fh:
            fh.write(f'{SVG}{CSS}<g id="d">' + rects(
                ('hall', 'landmarks', 'rm-f-building', 700, 200, 100, 100),
                ('moat', 'water', 'rm-f-water', 503, 100, 60, 380)) + '</g></svg>')
        with open(self.path('labels.json'), 'w') as fh:
            json.dump({'units': 'px', 'labels': [
                {'id': 'hall', 'type': 'building', 'anchor': {'map': [750, 250]}, 'leader': {'points': []},
                 'label': {'text': 'Hall', 'offset': [-500, 0], 'align': 'right'}}]}, fh)
        r = self.json_q('leaders')[0]
        self.assertEqual((r['own_building'], r['water_edges'], r['lines_crossed']), (['hall'], ['wall-1'], []))
        text = self.run_q('leaders')
        self.assertTrue(text.startswith('leaders: OK'), text)
        self.assertIn("also crosses the water's edge, which is fine: wall-1", text)


class PlacingTests(Labels):
    def rows(self, *labels):
        ds = [Q.Doc(self.path('drawing.svg'))]
        return [r['look'] for r in Q.label_rows([{**lab, 'id': f'l{i}'} for i, lab in enumerate(labels)], ds)]

    def test_far_from_what_it_names(self):
        """A label with no leader far from its point is worth a look, and not where the game map prints it so."""
        lab = {'type': 'building', 'anchor': {'map': [300, 300]}, 'label': {'text': 'Inn', 'offset': [0, 150]}}
        far, near, led, printed, area = self.rows(
            lab, {**lab, 'label': {'text': 'Inn', 'offset': [0, 40]}}, {**lab, 'leader': {'points': []}},
            {**lab, 'note': 'gamemap: printed at (290, 440)'}, {**lab, 'type': 'region', 'label': {
                'text': 'Inn', 'offset': [0, 90]}})
        self.assertRegex(far[0], r'^is 1\d\d px from what it names, with no leader$')
        self.assertEqual([near, led, printed, area], [[], [], [], []])

    def test_arrow_beside_its_road(self):
        """112's F005: the arrow kept the zone line's place, 27 px beside the end of the drawn road."""
        ex = lambda at, gap: {'type': 'exit', 'anchor': {'map': at}, 'arrow': {
            'angle': 0, 'gap': gap, 'length': 80}, 'label': {'text': 'East', 'offset': [140, 0]}}
        beside, straight, past = self.rows(ex([890, 927], 20), ex([900, 700], 12), ex([900, 700], 90))
        self.assertRegex(beside[0], r'arrow that starts 27 px beside its road: it starts at \(910, 927\)')
        self.assertEqual([x for x in straight if 'arrowhead' not in x], [])
        self.assertIn('starts 90 px past the end of its road', past[0])


    def test_an_arrowhead_on_a_text_or_a_line(self):
        """The head is 28 px long and 20 wide, its tip 8 px past the arrow's length; the shaft may cross a line."""
        ex = lambda gap, dx: {'type': 'exit', 'anchor': {'map': [900, 700]}, 'arrow': {'angle': 0, 'gap': gap, 'length': 80},
                              'label': {'text': 'East', 'offset': [dx, 0], 'align': 'left'}}
        clear, own = ([x for x in r if 'arrowhead' in x] for r in (self.rows(ex(12, 120))[0], self.rows(ex(12, 90))[0]))
        self.assertEqual((clear, own), ([], ['has an arrowhead on its own label']))
        L = Q._labels_mod()
        whole, head = L.arrow_shape(ex(12, 0))
        self.assertEqual([round(v) for v in head.bounds], [972, 690, 1000, 710])
        self.assertEqual(round(whole.bounds[0]), 912)
        lines = [('walls', 'wall-9', L.LineString([(985, 600), (985, 800)])), ('walls', 'wall-8', L.LineString([(940, 600), (940, 800)]))]
        self.assertEqual(L.head_hits(ex(12, 0), lines, {}), ['has an arrowhead on walls wall-9'])
        home = L.arrow_shape({**ex(12, 0), 'style': 'label.exit.residential'})[1]
        self.assertEqual(round(home.bounds[2] - home.bounds[0], 1), 22.4)


class LabelsFullTests(Labels):
    def test_full(self):
        rows = {r['id']: r for r in self.json_q('labels', '--full')}
        a = rows['shop.a']
        self.assertEqual((a['class'], a['size_px'], a['room'], a['anchor']), ('building', 34, 455, [630, 700]))
        self.assertEqual(a['sub_areas'], [455])
        self.assertEqual(a['leader'][0], [630, 700])
        self.assertEqual(a['frame'], [])
        self.assertIsNotNone(a['clearance']['px'])
        east = rows['place.east']
        self.assertEqual(east['frame'], ['right'])
        self.assertEqual(east['exits'], ['exit.zone_line:z1'])
        ex = rows['exit.zone_line:z1']                                       # compose's exit, its name resolved
        self.assertEqual(ex['text'], 'West Ronfaure')
        self.assertIn('compose', ex['placed_by'])
        text = self.run_q('labels', '--full', '--label', 'place.east')
        self.assertIn('past the grid frame (64-1984 px) on the right', text)
        self.assertIn('overlaps exit exit.zone_line:z1', text)
        plain = self.json_q('labels')
        self.assertNotIn('frame', plain[0])


class LabelspotTests(Labels):
    def test_rank_gives_a_leader(self):
        out = self.json_q('labelspot', '--label', 'shop.a', '--rank', '-n', 3)
        spots = out[0]['spots']
        self.assertEqual(len(spots), 3)
        best = spots[0]
        self.assertEqual(best['crosses'], [])
        self.assertEqual(best['gridlines'], 0)
        scores = [s['score'] for s in spots]
        self.assertEqual(scores, sorted(scores))
        self.assertIn('label.offset', best['set'])
        text = self.run_q('labelspot', '--label', 'shop.a', '--rank', '-n', 2)
        self.assertIn('set: label.offset=', text)

    def test_the_game_maps_place_is_the_target(self):
        """244's F003 (2026-12-21): a note `gamemap: printed at (X, Y)` is where labelspot looks first, not the anchor."""
        lab = {'id': 'x', 'note': 'gamemap: printed at (1300, 700)', 'anchor': {'map': [600, 600]}}
        a = type('A', (), {'area': None, 'within': None, 'at': None})()
        self.assertEqual(Q._labels_mod()._target_and_area(a, lab, [])[0], (1300.0, 700.0))
        a.at = (5, 6)
        self.assertEqual(Q._labels_mod()._target_and_area(a, lab, [])[0], (5, 6))          # --at still wins
        a.at = None
        self.assertEqual(Q._labels_mod()._target_and_area(a, {**lab, 'note': 'brief: x'}, [])[0], (600, 600))

    def test_a_range_in_a_note(self):
        """230's tavern (2026-12-22): a note that gives the printed text's box, x and y as ranges, stopped labelspot
        and labels. It is where the label goes; a note the code cannot read is plain text."""
        L = Q._labels_mod()
        for note, want in (('gamemap: printed at (941-1319, 376-409), leader into the tavern', (941, 376, 1319, 409)),
                           ('gamemap: printed on two lines at (894 \u2013 1094, 859.5-949)', (894, 859.5, 1094, 949)),
                           ('gamemap: at (160-280, 805)', (160, 805, 280, 805)), ('gamemap: (12.5, -3)', (12.5, -3, 12.5, -3)),
                           ('gamemap: in red at (in red at 160-280, 805)', None), ('gamemap: (1-2-3, 4)', None),
                           ('gamemap: (., -)', None), ('gamemap: (1.2.3, 4)', None), ('gamemap: left of it', None), ('', None)):
            self.assertEqual(L.printed_at({'note': note}), want, note)
        self.assertIsNone(L.printed_at(None))
        lab = {'id': 'x', 'note': 'gamemap: printed at (941-1319, 376-409)', 'anchor': {'map': [600, 600]}}
        a = type('A', (), {'area': None, 'within': None, 'at': None})()
        self.assertEqual(L._target_and_area(a, lab, [])[0], (1130, 392.5))
        self.assertTrue(L.as_printed(lab, box(1250, 380, 1300, 400)))
        self.assertFalse(L.as_printed(lab, box(100, 100, 200, 120)))
        doc = json.loads(json.dumps(LABELS))
        for x, note in zip(doc['labels'], ('gamemap: printed at (300-420, 690-720)', 'gamemap: (1-2-3, x)')):
            x['note'] = note
        with open(self.path('labels.json'), 'w') as fh:
            json.dump(doc, fh)
        self.assertTrue(self.json_q('labelspot', '--label', 'shop.a', '--label', 'shop.b', '--all')[0]['spots'])
        self.run_q('labels')

    def test_rank_tries_wrap_and_smaller(self):
        """With nothing clear (a ring of walls round the target), the wrap and the smaller class are tried too."""
        ring = ''.join(f'<polyline id="r{i}" class="rm-s-wall_built" points="{x},300 {x},1700"/>'
                       for i, x in enumerate(range(1000, 1700, 30)))
        with open(self.path('drawing.svg'), 'w') as fh:
            fh.write(DRAWING.replace('</g>\n<g id="room-455">', ring + '</g>\n<g id="room-455">'))
        out = self.json_q('labelspot', '--text', 'Grand Plaza Fountain', '--type', 'place', '--at', 1300, 1000,
                          '--radius', 60, '--rank', '-n', 40)
        variants = {s['variant'] for s in out['spots']}
        self.assertTrue(any(v.startswith('wrap') for v in variants), variants)
        self.assertTrue(any(v.startswith('type region') for v in variants), variants)

    def test_soft_layers(self):
        """--soft landmarks: the statue's lines count, not block."""
        hard = self.json_q('labelspot', '--size', 80, 20, '--at', 230, 230, '--radius', 6)['spots']
        soft = self.json_q('labelspot', '--size', 80, 20, '--at', 230, 230, '--radius', 6, '--soft', 'landmarks')
        self.assertEqual(hard, [])
        self.assertTrue(soft['spots'])

    def test_all_places_together(self):
        out = self.json_q('labelspot', '--label', 'shop.b', '--label', 'shop.c', '--all')
        self.assertEqual(sorted(x['id'] for x in out), ['shop.b', 'shop.c'])
        b1, b2 = (box(*x['spots'][0]['box']) for x in out)
        self.assertFalse(b1.intersects(b2))
        self.run_q('labelspot', '--label', 'shop.b', '--label', 'shop.c', code=2)        # several need --all

    def test_the_obstacles_are_grown_once(self):
        """A search ranks each label and its variants against the same obstacles: they are grown and put in a tree
        once for each --soft and --clear, and the spots are those of a scene that kept nothing."""
        L = Q._labels_mod()
        ds = [Q.Doc(self.path(n)) for n in ('drawing.svg', 'decor.svg')]
        labs = [x for x in LABELS['labels'] if x['id'].startswith('shop.')]

        def scene():
            return L.Scene(ds, [], (), [])

        def spots(sc, lab, soft, clear):
            return L.rank(lab, lab['anchor']['map'], lab['anchor']['map'], sc, None, 60, 6, clear, soft,
                          [('other', box(560, 480, 640, 520))], 200)
        one, grown = scene(), []
        real = L._grown
        with mock.patch.object(L, '_grown', side_effect=lambda g, c: grown.append(len(g)) or real(g, c)):
            for lab in labs * 2:
                for soft, clear in ((['landmarks'], 4), ([], 4), ([], 0)):
                    spots(one, lab, soft, clear)
        self.assertEqual(sum(n > 1 for n in grown), 3)                 # the scene's; the rest: the label to avoid, softs
        self.assertEqual(len(one.__dict__['_grown']), 3)
        for lab in labs:
            for soft, clear in ((['landmarks'], 4), ([], 0)):
                got = spots(one, lab, soft, clear)
                self.assertTrue(got)
                self.assertEqual(got, spots(scene(), lab, soft, clear))
                for _, s in got:                                       # the boxes' crossings, counted plainly
                    bx = box(*s['box'])
                    want = {n for lay, n, g in one.obs if lay not in soft
                            and bx.intersects(g.buffer(clear) if clear else g)}
                    self.assertEqual(want - set(s['crosses']), set(), s)

    def test_clear_zero_still_blocks_lines(self):
        """--clear 0 used to buffer the lines by 0, which empties them: every line stopped blocking."""
        ds = [Q.Doc(self.path('drawing.svg'))]
        found = Q.spots((60, 20), (500, 300), ds, radius=40, step=2, clear=0, keep=50)
        self.assertTrue(found)
        wall = ds[0].item('wall-1').geom
        self.assertFalse(any(box(*f['box']).intersects(wall) for f in found))


class Wall53Tests(unittest.TestCase):
    """235 decorator fix 2 (commit 85b3ad6 started from drawing cb56967): `labelspot --label place.firewater --area
    640 918 1120 962 --clear 0 --step 1` called the box 804 921.6 1076 957.4 clear while wall-53 runs through it."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        try:
            for name in ('drawing.svg', 'decor.svg', 'labels.json'):
                data = subprocess.run(['git', 'show', f'cb56967:zones/235/map1/{name}'], cwd=REPO, check=True,
                                      capture_output=True).stdout
                with open(os.path.join(self.dir, name), 'wb') as fh:
                    fh.write(data)
        except (OSError, subprocess.CalledProcessError):
            shutil.rmtree(self.dir)
            self.skipTest('the 235 drawing of commit cb56967 is not in this clone')
        self.old = Q.HERE
        Q.HERE = self.dir

    def tearDown(self):
        Q.HERE = self.old
        shutil.rmtree(self.dir)

    def test_no_false_clear(self):
        args = ['labelspot', '-f', 'drawing.svg', '-f', 'decor.svg', '--label', 'place.firewater', '--area', '640',
                '918', '1120', '962', '--clear', '0', '--step', '1', '-n', '5', '--json']
        import contextlib
        import io
        out = io.StringIO()
        cwd = os.getcwd()
        os.chdir(self.dir)
        try:
            with contextlib.redirect_stdout(out):
                self.assertEqual(Q.main(args), 0)
        finally:
            os.chdir(cwd)
        got = json.loads(out.getvalue())['spots']
        wall = Q.Doc(os.path.join(self.dir, 'drawing.svg')).item('wall-53').geom
        self.assertTrue(wall.intersects(box(804, 921.6, 1076, 957.4)))          # the box it called clear
        self.assertFalse(any(box(*s['box']).intersects(wall) for s in got))
        self.assertNotIn([804, 921.6, 1076, 957.4], [s['box'] for s in got])


class EditTests(Labels):
    def setUp(self):
        super().setUp()
        shutil.copyfile(self.path('labels.json'), self.path('out', 'labels.json'))

    def test_set_add_rm(self):
        self.run_q('label', 'set', 'shop.a', 'label.offset=[-200,10]', 'leader.shape=elbow', 'note=')
        a = self.labels('out', 'labels.json')['shop.a']
        self.assertEqual((a['label']['offset'], a['leader']['shape']), ([-200, 10], 'elbow'))
        self.assertNotIn('note', a)
        self.run_q('label', 'set', 'shop.b', 'leader.points.0=[-100,0]', 'label.sub=Shop')
        b = self.labels('out', 'labels.json')['shop.b']
        self.assertEqual((b['leader']['points'], b['label']['sub']), ([[-100, 0]], 'Shop'))
        out = self.run_q('label', 'add', '{"id": "shop.d", "type": "building", "anchor": {"map": [300, 300]}, '
                                         '"label": {"text": "Dyes"}}')
        self.assertIn('no "note"', out)
        self.assertIn('shop.d', self.labels('out', 'labels.json'))
        self.run_q('label', 'rm', 'shop.d', 'shop.c')
        self.assertEqual(sorted(self.labels('out', 'labels.json')), ['place.east', 'shop.a', 'shop.b'])
        self.assertEqual(self.labels('labels.json'), {lab['id']: lab for lab in LABELS['labels']})   # placed: as is

    def test_wrong_writes_nothing(self):
        before = self.labels('out', 'labels.json')
        self.run_q('label', 'set', 'nope', 'type=place', code=2)
        self.run_q('label', 'set', 'shop.a', 'id=shop.b', code=2)
        self.run_q('label', 'rm', 'shop.a', 'nope', code=2)
        self.run_q('label', 'add', '{"id": "shop.a", "anchor": {"map": [1, 1]}}', code=2)
        self.run_q('label', 'add', '{"id": "x"', code=2)
        self.run_q('label', 'set', 'shop.a', 'type=place', '-l', 'labels.json', code=2)     # a placed input
        self.assertEqual(self.labels('out', 'labels.json'), before)
        os.remove(self.path('out', 'labels.json'))
        self.run_q('label', 'rm', 'shop.a', code=2)
        self.assertIn('copy labels.json into out/', self.err)


class RoomTests(Labels):
    def test_room(self):
        r = self.json_q('room', '455')[0]
        self.assertEqual(r['source'], 'walkable.geojson (the baked floor)')
        self.assertEqual((r['height'], r['levels']), ([0, 4], [0]))
        self.assertEqual([o['id'] for o in r['outlines']], ['floor-10'])
        self.assertEqual(r['stacked'], [{'sub_area': 456, 'is': 'above', 'height': [6, 9]}])
        self.assertEqual(r['upper'], 456)
        self.assertEqual([m['marker'] for m in r['markers']], ['shopkeeper'])
        self.assertEqual(r['doors'], ['_d1'])
        self.assertEqual(r['labels'], ['shop.a'])
        x, y = r['anchor']                          # on its own floor, not under the room above
        self.assertTrue(610 <= x <= 790 and 610 <= y <= 790)
        self.assertFalse(650 < x < 790 and 650 < y < 790)
        self.assertEqual(self.json_q('room', 'room-455')[0]['sub_area'], 455)
        stack = self.json_q('room', '--at', 700, 700)
        self.assertEqual([x['sub_area'] for x in stack], [456, 455])           # upper first
        self.run_q('room', '999', code=2)
        self.run_q('room', '--at', 300, 300, code=2)
        self.assertIn('nearest is room', self.err)
        self.assertIn('upper of the stack: room 456', self.run_q('room', '455'))

    def test_rooms_geojson(self):
        """The floors come from rooms.geojson when it is there, the sandbox's walkable.geojson beside it or not
        (2026-12-21: that is an input only); in the repository, from walkable.geojson."""
        want = self.json_q('room', '455')[0]                               # walkable.geojson only
        with open(self.path('rooms.geojson'), 'w') as fh:
            json.dump({**ROOMS, 'features': ROOMS['features'][:1]}, fh)
        self.assertEqual(len(self.json_q('room', '455')[0]['stacked']), 0)  # one room in rooms.geojson: it wins
        with open(self.path('rooms.geojson'), 'w') as fh:
            json.dump(ROOMS, fh)
        os.remove(self.path('walkable.geojson'))
        got = self.json_q('room', '455')[0]
        self.assertEqual(got.pop('source'), 'rooms.geojson (the baked floor)')
        want.pop('source')
        self.assertEqual(got, want)
        self.assertTrue(self.json_q('leaders', '--label', 'shop.a')[0]['end']['on_room_floor'])

    def test_only_the_box_known(self):
        """With neither file the floor is unknown: no verdict on a leader's end, no anchor, outlines by name only."""
        os.remove(self.path('walkable.geojson'))
        r = self.json_q('room', '455')[0]
        self.assertEqual(r['source'], 'unknown: no rooms.geojson or walkable.geojson here')
        for k in ('floor', 'height', 'levels', 'drawn_layers', 'stacked', 'upper', 'markers', 'anchor'):
            self.assertIsNone(r[k], k)
        self.assertEqual(r['boxes'], [[615, 590, 645, 612]])
        self.assertEqual(r['outlines'], [{'id': 'floor-10', 'share': None}])                 # its group is room-455
        self.assertEqual((r['doors'], r['labels']), (['_d1'], ['shop.a']))
        self.assertEqual(self.json_q('room', '456')[0]['outlines'], [])                      # no outline has its name
        text = self.run_q('room', '455')
        self.assertIn('data floor unknown', text)
        self.assertIn('no anchor suggested', text)
        self.assertEqual([x['sub_area'] for x in self.json_q('room', '--at', 630, 600)], [455, 456])     # the trigger
        self.run_q('room', '--at', 700, 700, code=2)
        self.assertIn('is not known', self.err)
        a = self.json_q('leaders', '--label', 'shop.a')[0]
        self.assertIsNone(a['end']['on_room_floor'])
        self.assertIsNone(a['end']['room_floor_px'])
        self.assertIsNone(a['end']['sub_areas'])
        self.assertEqual(a['own_outline_crossed'], ['floor-10'])
        self.assertTrue(any('is not known' in n for n in a['notes']), a['notes'])
        self.assertFalse(any(' off room' in n or 'ends on room' in n for n in a['notes']), a['notes'])
        self.assertIsNone({x['id']: x for x in self.json_q('labels', '--full')}['shop.a']['sub_areas'])

    def test_one_room_without_a_floor(self):
        """A sub-area the floors file has no floor for is unknown on its own; the others are judged."""
        with open(self.path('walkable.geojson'), 'w') as fh:
            json.dump({**WALKABLE, 'features': WALKABLE['features'][:1]}, fh)
        r = self.json_q('room', '456')[0]
        self.assertEqual((r['source'], r['anchor']), ('unknown: walkable.geojson has no floor for it', None))
        self.assertEqual(self.json_q('room', '455')[0]['stacked'], [])
        self.assertEqual([x['sub_area'] for x in self.json_q('room', '--at', 700, 700)], [455])
        self.assertEqual([(x['sub_area'], x['floor']) for x in self.json_q('room', '--at', 630, 600)], [(456, None)])
        self.run_q('room', '--at', 300, 300, code=2)
        self.assertIn('not known: the floor of room 456', self.err)

    def test_room_not_in_the_data(self):
        doc = json.loads(json.dumps(LABELS))
        doc['labels'][0]['room'] = 999
        with open(self.path('labels.json'), 'w') as fh:
            json.dump(doc, fh)
        self.assertIn('features.geojson has no such room', self.run_q('leaders', '--label', 'shop.a'))


class Rooms245Tests(Folder):
    """The rooms of Lower Jeuno as committed (282a580), in px as a sandbox holds them: every sub-area box is a trigger
    at the door (under 5% of the room), so read as the floor it called a leader ending mid-room off it."""

    def setUp(self):
        super().setUp()
        docs = {}
        for name in ('drawing.svg', 'features.geojson', 'walkable.geojson'):
            got = subprocess.run(['git', 'show', f'282a580:zones/245/map1/{name}'], cwd=REPO, capture_output=True)
            if got.returncode:
                self.skipTest('commit 282a580 is not in this clone')
            docs[name] = got.stdout.decode('utf-8')
        with open(self.path('drawing.svg'), 'w', encoding='utf-8') as fh:
            fh.write(docs['drawing.svg'])
        with open(self.path('features.geojson'), 'w') as fh:
            json.dump(LY.px_geojson(json.loads(docs['features.geojson'])), fh)
        walk = json.loads(docs['walkable.geojson'])
        walk['features'] = [f for f in walk['features'] if f['properties']['kind'] == 'interior']
        self.rooms = LY.px_geojson(walk)

    def label(self, room, at):
        with open(self.path('labels.json'), 'w') as fh:
            json.dump({'units': 'px', 'labels': [{
                'id': 'x', 'type': 'building', 'room': room, 'anchor': {'map': at}, 'note': 'x',
                'label': {'text': 'Shop', 'offset': [200, 0]}, 'leader': {'points': []}}]}, fh)

    def test_with_rooms_geojson(self):
        with open(self.path('rooms.geojson'), 'w') as fh:
            json.dump(self.rooms, fh)
        self.assertEqual(self.json_q('room', '458')[0]['outlines'][0], {'id': 'floor-21', 'share': 0.96})
        self.assertEqual(self.json_q('room', '463')[0]['outlines'][0]['id'], 'floor-26')
        self.assertEqual(len(self.rooms['features']), 13)
        for f in self.rooms['features']:
            sa, floor = f['properties']['sub_area'], shape(f['geometry'])
            at = self.json_q('room', sa)[0]['anchor']
            self.assertLessEqual(floor.distance(Point(at)), 0.1, sa)
            self.label(sa, at)
            self.assertTrue(self.json_q('leaders')[0]['end']['on_room_floor'], sa)

    def test_without(self):
        with open(self.path('features.geojson')) as fh:
            feats = json.load(fh)['features']
        for f in self.rooms['features']:
            sa, floor = f['properties']['sub_area'], shape(f['geometry'])
            trigger = [shape(x['geometry']) for x in feats if x['properties'].get('param') == sa
                       and x['properties']['kind'] == 'sub_area']
            self.assertTrue(trigger, sa)
            self.assertLess(sum(floor.intersection(g).area for g in trigger), 0.05 * floor.area, sa)
            r = self.json_q('room', sa)[0]
            self.assertIsNone(r['anchor'], sa)
            c = floor.representative_point()
            self.label(sa, [c.x, c.y])
            self.assertIsNone(self.json_q('leaders')[0]['end']['on_room_floor'], sa)
        self.assertEqual(self.json_q('room', '458')[0]['outlines'][0], {'id': 'floor-21', 'share': None})


class InsideAndAtTests(Labels):
    def test_inside_closes_open_lines(self):
        r = self.json_q('inside', 'floor-10', 700, 700, 610, 590)
        self.assertTrue(r['closed_from_open_lines'])
        self.assertEqual([p['inside'] for p in r['points']], [True, False])
        self.assertEqual(r['points'][0]['edge_px'], 100)
        self.run_q('inside', 'floor-10', 700, code=2)
        self.run_q('inside', 'nope', 1, 2, code=2)

    def test_room_open_at_two_doors(self):
        """The strip between two doors (x 690 to 710) is inside the room: for inside, room, labelspot and leaders."""
        old = ('<polyline id="floor-10" data-layer="interiors" class="rm-s-detail" '
               'points="640,600 800,600 800,800 600,800 600,600 620,600"/>')
        self.assertIn(old, DRAWING)
        with open(self.path('drawing.svg'), 'w') as fh:
            fh.write(DRAWING.replace(old, '<path id="floor-10" data-layer="interiors" class="rm-s-detail" d="M690,600 '
                                     'L600,600 L600,800 L690,800 M710,800 L800,800 L800,600 L710,600"/>'))
        r = self.json_q('inside', 'floor-10', 700, 700, 650, 700, 750, 700, 700, 590)
        self.assertEqual([p['inside'] for p in r['points']], [True, True, True, False])
        self.assertEqual(r['points'][0]['edge_px'], 100)                   # no edge along the strip
        self.assertEqual(self.json_q('room', '455')[0]['outlines'], [{'id': 'floor-10', 'share': 1.0}])
        args = ('labelspot', '--size', 120, 30, '--at', 700, 660, '--within', 'floor-10')
        self.assertIn('[640', json.dumps(self.json_q(*args)))              # wider than either half of the room
        self.assertIn('[640', json.dumps(self.json_q(*args, '--rank')))

    def test_at_reports_decor_fills(self):
        """The statue is an unfilled closed outline in the decor: a point in it is inside, however far its lines."""
        rows = [r for r in self.json_q('at', 230, 230) if r['file'] == 'decor.svg']
        self.assertEqual([(r['id'], r['inside'], r['distance']) for r in rows], [('statue', True, 30)])


class DecorVsDrawingTests(Labels):
    def test_changes(self):
        os.makedirs(self.path('previous'))
        shutil.copyfile(self.path('drawing.svg'), self.path('previous', 'drawing.svg'))
        new = (DRAWING.replace('points="500,100 500,520"', 'points="230,100 230,520"')       # onto the statue
               .replace('d="M100,100 L900,100 L900,900 L100,900 Z"', 'd="M100,100 L900,100 L900,680 L100,680 Z"'))
        with open(self.path('drawing.svg'), 'w') as fh:
            fh.write(new)
        out = self.json_q('decor-vs-drawing')
        rows = {r['id']: r['why'] for r in out['touched']}
        self.assertEqual(out['drawing_changes'], {'added': 0, 'removed': 0, 'changed': 2})
        self.assertIn('touches the changed wall-1', rows['statue'][0])
        self.assertEqual(rows['shop.b'], ['its leader crosses the changed wall-1'])      # not floor-1's still edge
        self.assertTrue(any('leader crossed wall-1' in w for w in rows['shop.c']), rows['shop.c'])
        self.assertNotIn('shop.a', rows)               # its anchor is still on floor-10
        os.makedirs(self.path('previous', 'r2'))
        shutil.copyfile(self.path('drawing.svg'), self.path('previous', 'r2', 'drawing.svg'))
        self.assertEqual(self.json_q('decor-vs-drawing')['touched'], [])        # the newest round is the base
        shutil.rmtree(self.path('previous'))
        self.run_q('decor-vs-drawing', code=2)

    def test_decor_check(self):
        """Fixes of 2026-12-20, 7: a fill up to the middle of a wall (245's F019), a line that sticks out of its room
        (F023). Not: a fill beside the wall, a stencil, water, a line in the room or one that only passes through it."""
        item = lambda i, kind, d, cls: f'<path id="{i}" data-layer="{kind}" class="{cls}" d="{d}"/>'
        fill, thin = 'rm-s-detail rm-f-building', 'rm-s-detail'
        decor = DECOR.replace('</g>', ''.join((
            item('gold', 'landmarks', 'M500,200 L560,200 L560,300 L500,300 Z', fill),
            item('gold-in', 'landmarks', 'M503,350 L560,350 L560,400 L503,400 Z', fill),
            item('inn', 'landmarks', 'M480,200 L560,200 L560,300 L480,300 Z', 'rm-f-building rm-s-building'),    # R-06
            item('pond', 'water', 'M480,200 L500,200 L500,300 L480,300 Z', 'rm-f-water'),
            item('stall', 'decorations', 'M700,650 L801.5,650', thin),
            item('stall-in', 'decorations', 'M700,700 L800,700', thin),
            item('path', 'decorations', 'M400,750 L880,750', thin),
            *(f'<use id="{i}" data-layer="landmarks" {mark}href="#rm-ship-ferry" x="700" y="200" width="198.4" height="198.4"/>'
              for i, mark in (('ferry', ''), ('ferry-2', 'data-live="ship" '))))) + '</g>')
        with open(self.path('decor.svg'), 'w') as fh:
            fh.write(decor)
        got = self.json_q('decor-check')
        self.assertEqual([(r['kind'], r['id'], r['on']) for r in got],
                         [('fill', 'gold', 'wall-1'), ('line', 'stall', 'floor-10'), ('mark', 'ferry', 'data-live')])
        self.assertGreaterEqual(got[0]['px'], 100)
        self.assertEqual(got[1]['px'], 1.5)
        text = self.run_q('decor-check')
        self.assertEqual(text.splitlines()[0], 'decor-check: NOT OK, 3 to look at: gold on the wall wall-1; stall out '
                                               'of the room floor-10; ferry without data-live')                # verdict first (2026-12-21)
        self.assertIn('gold: its fill lies on the wall wall-1 for', text)
        self.assertIn('ferry: a ship without data-live="ship", so the addon would show it twice', text)
        self.assertIn('stall: sticks 1.5 px out of the room outline floor-10', text)
        os.remove(self.path('decor.svg'))
        self.run_q('decor-check', code=2)


class StandaloneTests(unittest.TestCase):
    def test_svgq_without_svglabels(self):
        """A sandbox with svgq.py alone (before agent-in places svglabels.py) still runs svgq; the label commands
        say what is missing."""
        d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, d)
        shutil.copyfile(os.path.join(REPO, 'tools', 'mapgen', 'agent', 'svgq.py'), os.path.join(d, 'svgq.py'))
        with open(os.path.join(d, 'drawing.svg'), 'w') as fh:
            fh.write(DRAWING)
        run = lambda *a: subprocess.run([sys.executable, os.path.join(d, 'svgq.py'), *a], cwd=d, capture_output=True,
                                        text=True)
        got = run('list', '--layer', 'walls')
        self.assertEqual(got.returncode, 0, got.stderr)
        self.assertIn('wall-1', got.stdout)
        got = run('labelspot', '--size', '10', '10', '--at', '300', '300', '--rank')
        self.assertEqual(got.returncode, 2)
        self.assertIn('svglabels.py is not beside svgq.py', got.stderr)


if __name__ == '__main__':
    unittest.main()
