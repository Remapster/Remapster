"""SPEC 28, plan F.1 #1, #3, #14: agent/svgedit.py (svgq path, cut, move, straighten, join, snap, split-hidden, nextid, and
id="auto" in svgq add), and the ids it keeps (plan D.3)."""
import json
import os
import shutil
import subprocess
import sys
import unittest

import shapely
from shapely.geometry import LineString, box

from tools.mapgen import layout
from tools.mapgen.tests.test_compose import committed
from tools.mapgen.tests.test_svgq import CSS, REPO, Folder, Q

E = Q.helper('svgedit')
W = 'class="rm-s-wall_built"'
DRAWING = f'''<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">
{CSS}
<g id="market" data-name="Market">
  <path id="floor-1" class="rm-f-floor_built" d="M100,100 L500,100 L500,300 L100,300 Z"/>
  <path id="floor-2" data-layer="floor-L1" class="rm-f-floor_built" d="M200,400 L300,400 L300,500 L200,500 Z"/>
  <path id="wall-t3f9a" {W} data-layer="walls" data-trace="L0" data-h="1.50" d="M100,100 L300,100 L300,200"/>
  <polyline id="wall-2" {W} points="300,200 400,200"/>
  <path id="wall-3" {W} d="M600,100 A50,50 0 0 1 700,100"/>
  <path id="wall-4" {W} d="M800,100 L820,100.4 L840,99.7 L900,100 L900.4,200"/>
  <line id="wall-5" {W} x1="700" y1="300" x2="760" y2="300"/>
  <line id="wall-6" {W} x1="764" y1="304" x2="764" y2="360"/>
  <path id="wall-tabc12" {W} data-trace="L0" d="M150,450 L350,450"/>
  <path id="wall-tabc13" {W} data-trace="L1" d="M210,420 L290,420"/>
  <path id="wall-tabc14" {W} data-trace="L0" d="M220,480 L280,480"/>
  <path id="wall-tabc15" {W} data-trace="L0" d="M150,400 L350,400"/>
  <polyline id="wall-9" {W} points="250,380 250,520"/>
</g>
<g id="rooms" data-name="Rooms">
  <polygon id="floor-7" data-layer="interiors" data-sub-area="466" class="rm-s-detail" points="1000,100 1100,100 1100,200 1000,200"/>
</g>
</svg>
'''


def door(rid, x0, y0, x1, y1, kind='door'):
    return {'type': 'Feature', 'id': f'{kind}.{rid}', 'properties': {'kind': kind, 'rid': rid},
            'geometry': {'type': 'Polygon', 'coordinates': [[[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]]}}


FEATURES = {'type': 'FeatureCollection', 'units': 'px', 'features': [
    door('_6t6', 1040, 99.8, 1050, 100.2), door('_6t7', 1099, 140, 1101, 152), door('_6t8', 1600, 1600, 1610, 1601),
    door('z6u0', 180, 98, 220, 102, kind='zone_line')]}


class EditFolder(Folder):
    def setUp(self):
        super().setUp()
        self.out = self.path('out', 'drawing.svg')
        for p in (self.path('drawing.svg'), self.out):
            with open(p, 'w') as fh:
                fh.write(DRAWING)
        with open(self.path('features.geojson'), 'w') as fh:
            json.dump(FEATURES, fh)

    def read(self):
        with open(self.out) as fh:
            return fh.read()

    def doc(self):
        return Q.Doc(self.out)

    def add(self, *xml):
        for x in xml:
            self.run_q('add', 'market', x)

    def coords(self, ident):
        return [[tuple(round(v, 2) for v in p) for p in pts] for pts, _ in self.doc().item(ident).rings]

    def refused(self, *args):
        """A wrong command: exit code 2, nothing written; its message."""
        was = self.read()
        self.run_q(*args, code=2)
        self.assertEqual(self.read(), was)
        return self.err


class PathTests(EditFolder):
    def test_points_are_numbered_through_the_element(self):
        r = self.json_q('path', 'wall-t3f9a')[0]
        self.assertEqual([(p['i'], p['x'], p['y']) for p in r['subpaths'][0]['points']], [(0, 100, 100), (1, 300, 100), (2, 300, 200)])
        self.assertEqual(r['subpaths'][0]['points'][2]['meets'], ['wall-2'])
        self.assertEqual(r['subpaths'][0]['points'][1]['px'], 200)
        self.assertIn('arc r 50 157', self.run_q('path', 'wall-3'))
        self.assertIn('closed, 4 points, 400 px', self.run_q('path', 'floor-7'))
        self.assertIn('no element wall-99', self.refused('path', 'wall-99'))

    def test_path_data_round_trip(self):
        """Every command, relative and absolute, comes back as the same line."""
        for d in ('M10,10 h20 v20 l-5,5 H5 V15 z', 'M0,0 C10,0 20,10 20,20 S30,40 40,40 q10,0 10,10 t10,10',
                  'm5,5 a10,5 30 1 0 10,10 l5,0 M50,50 l5,5 z l10,0', 'M0,0 L10,0 L10,10 L0,0'):
            subs = E.path_subs(d)
            was = shapely.union_all([Q.line_of(p, c) for p, c, _ in Q.path_rings(d)])
            now = shapely.union_all([Q.line_of(p, c) for p, c, _ in Q.path_rings(E.path_data(subs))])
            self.assertLess(was.hausdorff_distance(now), 1e-3, d)

    def test_halves_of_curves_lie_on_the_curve(self):
        p, q = (0, 0), (100, 0)
        for seg in (('A', 60, 60, 0, 1, 1), ('A', 80, 60, 20, 0, 0), ('C', 10, 50, 90, 50), ('Q', 50, 80)):
            whole = LineString([p, *E.flat(p, seg, q, 200)])
            a, m, b = E.halves(p, seg, q, 0.8)
            for part in (LineString([p, *E.flat(p, a, m)]), LineString([m, *E.flat(m, b, q)])):
                self.assertLess(max(whole.distance(shapely.Point(c)) for c in part.coords), 0.05, seg)


class CutTests(EditFolder):
    def test_box_gives_two_pieces_with_the_lineage(self):
        self.assertIn('added    wall-t3f9a.1', self.run_q('cut', 'wall-t3f9a', '--box', 150, 90, 180, 110))
        d = self.doc()
        self.assertIsNone(d.item('wall-t3f9a'))
        self.assertEqual(self.coords('wall-t3f9a.1'), [[(100, 100), (150, 100)]])
        self.assertEqual(self.coords('wall-t3f9a.2'), [[(180, 100), (300, 100), (300, 200)]])
        for i in ('wall-t3f9a.1', 'wall-t3f9a.2'):
            el = d.by_id[i]
            self.assertEqual((el.get('data-trace'), el.get('data-h'), el.get('class'), el.getparent().get('id')),
                             ('L0', '1.50', 'rm-s-wall_built', 'market'))
            self.assertTrue(layout.PIECE.match(i))
        self.run_q('cut', 'wall-t3f9a.2', '--points', '1:1')               # a cut of a piece
        self.assertEqual(self.coords('wall-t3f9a.2.1'), [[(180, 100), (300, 100)]])
        self.assertEqual(self.coords('wall-t3f9a.2.2'), [[(300, 100), (300, 200)]])
        self.assertIn('\n  <path id="wall-t3f9a.2.2"', self.read())

    def test_keep_and_one_piece_left(self):
        self.json_q('cut', 'wall-t3f9a', '--box', 150, 90, 180, 110, '--keep')
        self.assertEqual(self.coords('wall-t3f9a.2'), [[(150, 100), (180, 100)]])
        self.json_q('cut', 'wall-2', '--box', 380, 190, 420, 210)         # trimmed: one piece keeps the id
        self.assertEqual(self.coords('wall-2'), [[(300, 200), (380, 200)]])

    def test_a_ring_cut_at_a_point_is_open(self):
        self.add(f'<path id="wall-50" {W} d="M1300,300 L1400,300 L1400,400 L1300,400 Z"/>')
        out = self.json_q('cut', 'wall-50', '--points', '2:2')
        self.assertTrue(out['changed'])
        self.assertIn('open, 5 points', self.run_q('path', 'wall-50'))
        self.run_q('straighten', 'wall-50', '--axis')                     # and a later edit leaves it open
        self.assertNotIn('Z', self.doc().by_id['wall-50'].get('d'))
        self.run_q('cut', 'wall-50', '--points', '2:2')
        self.assertEqual(self.coords('wall-50.1'), [[(1400, 400), (1300, 400), (1300, 300)]])

    def test_subpaths_not_cut_stay_together(self):
        self.add(f'<path id="wall-51" {W} d="M1300,300 L1400,300 M1300,310 L1400,310 M1300,320 L1400,320"/>')
        out = self.json_q('cut', 'wall-51', '--box', 1340, 305, 1350, 315)
        self.assertEqual(out['pieces'], {'wall-51': ['wall-51.1', 'wall-51.2', 'wall-51.3']})
        self.assertEqual(self.coords('wall-51.3'), [[(1300, 300), (1400, 300)], [(1300, 320), (1400, 320)]])
        self.json_q('cut', 'wall-51.3', '--box', 1390, 295, 1410, 305)    # only trimmed: one element, same id
        self.assertEqual(self.coords('wall-51.3')[0], [(1300, 300), (1390, 300)])

    def test_new_points_on_whole_px(self):
        self.add(f'<path id="wall-52" {W} d="M1300,300 L1400,300"/>', f'<path id="wall-53" {W} d="M1300,400 L1400,500"/>',
                 f'<path id="wall-54" {W} d="M1300,600.4 L1400,600.4"/>', f'<path id="wall-55" {W} d="M1300,700 L1400,737"/>')
        for ident in ('wall-52', 'wall-53', 'wall-54', 'wall-55'):
            self.run_q('cut', ident, '--box', 1340.3, 0, 1360.4, 1000)
        self.assertEqual([self.coords(f'wall-{n}.1')[0][1] for n in (52, 53, 54)], [(1340, 300), (1340, 440), (1340, 600.4)])
        line = LineString([(1300, 700), (1400, 737)])
        self.assertLess(line.distance(shapely.Point(self.coords('wall-55.1')[0][1])), 0.1)      # tenths: not bent

    def test_a_taken_piece_id_is_not_used_again(self):
        self.add(f'<path id="wall-2.1" {W} d="M0,0 L9,9"/>')
        self.assertEqual(self.json_q('cut', 'wall-2', '--points', '0:1', '--keep')['changed'], False)
        out = self.json_q('cut', 'wall-2', '--box', 340, 190, 350, 210)
        self.assertEqual(out['pieces'], {'wall-2': ['wall-2.2', 'wall-2.3']})

    def test_a_room_opens_at_its_doors_as_one_element(self):
        self.run_q('cut', 'floor-7', '--door', '_6t6')
        it = self.doc().item('floor-7')
        self.assertEqual((it.tag, it.layer, it.el.get('data-sub-area')), ('polyline', 'interiors', '466'))
        self.assertEqual(self.coords('floor-7'), [[(1050, 100), (1100, 100), (1100, 200), (1000, 200), (1000, 100), (1040, 100)]])
        self.run_q('cut', 'floor-7', '--door', 'door._6t7')
        it = self.doc().item('floor-7')
        self.assertEqual((it.tag, len(it.rings)), ('path', 2))
        rows = {r['id']: r for r in self.json_q('doors')}
        self.assertEqual([rows[k]['status'] for k in ('_6t6', '_6t7')], ['open', 'open'])

    def test_exit_points_and_arcs(self):
        self.json_q('cut', 'wall-t3f9a', '--exit', 'exit.zone_line:z6u0')
        self.assertEqual(self.coords('wall-t3f9a.1'), [[(100, 100), (180, 100)]])
        self.json_q('cut', 'wall-3', '--box', 640, 0, 660, 200)
        a, b = self.doc().item('wall-3.1'), self.doc().item('wall-3.2')
        self.assertIn('A50,50', a.el.get('d'))                              # still an arc
        whole = LineString(Q.path_rings('M600,100 A50,50 0 0 1 700,100', 64)[0][0])
        for it in (a, b):
            self.assertLess(max(whole.distance(shapely.Point(c)) for c in shapely.get_coordinates(it.geom)), 0.3)
        self.assertAlmostEqual(a.geom.bounds[2], 640, delta=0.1)
        self.json_q('cut', 'floor-7', '--points', '3:1')                    # over a ring's start: 3, 0, 1 go
        self.assertEqual(self.coords('floor-7'), [[(1100, 100), (1100, 200), (1000, 200)]])

    def test_nothing_is_cut(self):
        self.assertIn('it is 90.0 px away', self.refused('cut', 'wall-t3f9a', '--box', 290, 290, 310, 400))
        self.assertIn('wholly in', self.refused('cut', 'wall-5', '--box', 600, 200, 800, 400))
        self.assertIn('filled area', self.refused('cut', 'floor-1', '--box', 100, 100, 120, 120))
        self.assertIn('no door _zz', self.refused('cut', 'wall-2', '--door', '_zz'))
        self.assertIn('does not run through door _6t8', self.refused('cut', 'wall-2', '--door', '_6t8'))
        self.assertIn('0 to 1', self.refused('cut', 'wall-2', '--points', '0:5'))
        self.assertIn('not in an out/ folder', self.refused('cut', 'wall-2', '--points', '0:1', '-f', 'drawing.svg'))

    def test_dry_run_prints_the_diff_and_writes_nothing(self):
        was = self.read()
        for args in (('cut', 'wall-t3f9a', '--box', 150, 90, 180, 110), ('move', 'wall-2', '--dx', 5),
                     ('straighten', 'wall-4'), ('join', 'wall-5', 'wall-6'), ('snap', '--apply'),
                     ('split-hidden', 'wall-9'), ('add', 'market', f'<path id="auto" {W} d="M0,0 L9,9"/>')):
            wet = self.run_q(*args)
            self.assertNotEqual(self.read(), was, args)
            with open(self.out, 'w') as fh:
                fh.write(was)
            dry = self.run_q(*args, '--dry-run')
            self.assertEqual(self.read(), was, args)
            self.assertIn('would', dry)
            self.assertEqual(dry.splitlines()[-1:], wet.splitlines()[-1:] if args[0] != 'add' else dry.splitlines()[-1:])
        os.remove(self.out)
        self.assertIn('would change', self.run_q('move', 'wall-2', '--dx', 5, '--dry-run'))          # the placed file


class MoveTests(EditFolder):
    def test_a_point_and_the_line_left_behind(self):
        out = self.json_q('move', 'wall-t3f9a', '--point', 2, 300, 220)
        self.assertEqual(self.coords('wall-t3f9a'), [[(100, 100), (300, 100), (300, 220)]])
        self.assertEqual([c['id'] for c in out['diff']['changed']], ['wall-t3f9a'])
        self.assertEqual(out['notes'], [])                                # wall-2 still ends on it
        out = self.json_q('move', 'wall-t3f9a', '--point', 2, 290, 180, '--point', 1, 290, 100)
        self.assertIn('wall-2 met it at 300,200', out['notes'][0])

    def test_whole_elements(self):
        self.run_q('move', 'wall-3', 'wall-5', 'floor-7', '--dx', -10, '--dy', 2.5)
        d = self.doc()
        self.assertEqual(d.by_id['wall-3'].get('d'), 'M590,102.5 A50,50 0 0 1 690,102.5')
        self.assertEqual((d.by_id['wall-5'].tag.split('}')[1], d.by_id['wall-5'].get('x1')), ('line', '690'))
        self.assertEqual(d.item('floor-7').tag, 'polygon')

    def test_a_turned_stencil_moves_on_the_map(self):
        with open(self.path('out', 'decor.svg'), 'w') as fh:
            fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048"><g id="market"><g id="well" '
                     f'data-layer="landmarks"><use id="u" href="#x" x="296" y="95" width="24" height="10" '
                     f'transform="rotate(90 308 100)"/><circle cx="5" cy="6" r="2"/></g></g></svg>')
        f = ('-f', self.path('out', 'decor.svg'))
        was = Q.Doc(f[1])
        self.run_q('move', 'well', '--dx', 10, '--dy', 4, *f)
        for a, b in zip(was.items, Q.Doc(f[1]).items):
            self.assertLess(shapely.affinity.translate(a.geom, 10, 4).hausdorff_distance(b.geom), 0.01)
        self.assertIn('transform', self.refused('move', 'u', '--point', 0, 1, 1, *f))

    def test_wrong(self):
        self.assertIn('give --point', self.refused('move', 'wall-2'))
        self.assertIn('no point 7', self.refused('move', 'wall-2', '--point', 7, 1, 1))
        self.assertIn('one element', self.refused('move', 'wall-2', 'wall-3', '--point', 0, 1, 1))


class StraightenTests(EditFolder):
    def test_tol_and_axis(self):
        self.run_q('straighten', 'wall-4')
        self.assertEqual(self.coords('wall-4'), [[(800, 100), (900, 100), (900.4, 200)]])
        self.run_q('straighten', 'wall-4', '--axis')
        (a, b, c), = self.coords('wall-4')
        self.assertEqual((a[1], b, c), (100, (900, 100), (900, 200)))
        self.assertIn('nothing to change', self.run_q('straighten', 'wall-4', '--axis'))

    def test_joints_and_arcs_stay(self):
        self.add(f'<path id="wall-20" {W} d="M1300,100 L1320,100.5 L1400,100 A20,20 0 0 1 1420,120 L1420,160 L1420,200"/>',
                 f'<path id="wall-21" {W} d="M1320,100.5 L1320,80"/>')
        out = self.json_q('straighten', 'wall-20')
        self.assertEqual(self.doc().by_id['wall-20'].get('d'),
                         'M1300,100 L1320,100.5 L1400,100 A20,20 0 0 1 1420,120 L1420,200')
        self.assertIn('1320,100.5', out['notes'][0])

    def test_a_ring(self):
        self.add(f'<path id="wall-22" {W} d="M1300,300 L1350,300.3 L1400,300 L1400,400 L1300,400 Z"/>')
        self.run_q('straighten', 'wall-22')
        self.assertEqual(sorted(self.coords('wall-22')[0]), [(1300, 300), (1300, 400), (1400, 300), (1400, 400)])


class JoinTests(EditFolder):
    def test_a_corner_keeps_the_first_id(self):
        self.run_q('join', 'wall-5', 'wall-6')
        self.assertEqual(self.coords('wall-5'), [[(700, 300), (764, 300), (764, 360)]])
        d = self.doc()
        self.assertIsNone(d.item('wall-6'))
        self.assertEqual(d.by_id['wall-5'].get('data-joined'), 'wall-6')

    def test_a_shared_end_in_either_direction(self):
        self.run_q('join', 'wall-2', 'wall-t3f9a')
        self.assertEqual(self.coords('wall-2'), [[(100, 100), (300, 100), (300, 200), (400, 200)]])
        self.assertEqual(self.doc().by_id['wall-2'].get('data-joined'), 'wall-t3f9a')
        self.add(f'<path id="wall-30" {W} d="M405,200 L450,200"/>')         # straight on over a gap
        self.run_q('join', 'wall-30', 'wall-2')
        self.assertEqual(self.coords('wall-30'), [[(100, 100), (300, 100), (300, 200), (450, 200)]])
        self.assertEqual(self.doc().by_id['wall-30'].get('data-joined'), 'wall-2 wall-t3f9a')

    def test_too_far_and_closed(self):
        self.assertIn('100.0 px apart', self.refused('join', 'wall-3', 'wall-4'))
        self.assertIn('no two open ends', self.refused('join', 'floor-7', 'wall-4'))
        self.add(f'<path id="wall-31" {W} d="M1300,300 L1400,300 L1400,400 L1300,400 L1300,303"/>')
        self.run_q('join', 'wall-31', 'wall-31')
        self.assertTrue(self.doc().by_id['wall-31'].get('d').endswith('Z'))
        self.assertEqual(len(self.coords('wall-31')[0]), 4)

    def test_a_cut_joined_again_and_traced_list(self):
        from tools.mapgen.geolines import clean, walls
        with open(self.path('walls.svg'), 'w') as fh:
            fh.write(walls.svg([('L0', [clean.Line([(700, 700, 0), (800, 700, 0)]), clean.Line([(800, 700, 0), (800, 800, 0)])])]))
        a, b = (r['id'] for r in self.json_q('traced', 'list')['lines'])
        self.run_q('traced', 'copy', '--all', '--area', 'market')
        status = lambda: [r['status'] for r in self.json_q('traced', 'list')['lines']]
        self.run_q('join', a, b)
        self.assertEqual(status()[1], f'joined into {a}')
        self.run_q('cut', a, '--box', 740, 690, 750, 710)
        self.assertTrue(status()[0].startswith('cut into 2'))


    def test_edits_read_by_diff_traced_and_remap(self):
        """T1b's svgq diff --traced and traced remap follow the ids cut, join, move and straighten leave."""
        from tools.mapgen.geolines import clean, walls
        ln = lambda *pts: clean.Line([(x, y, 0) for x, y in pts])

        def trace(name, shift):
            with open(self.path(name), 'w') as fh:
                fh.write(walls.svg([('L0', [ln((700 + shift, 700), (800, 700)), ln((800, 700), (800, 800)),
                                            ln((900, 700), (950, 700.4), (1000, 700)), ln((900, 900), (1000, 900))])]))
            return [r['id'] for r in self.json_q('traced', 'list', '--walls', name)['lines']]
        a, b, c, d = trace('walls.svg', 0)
        self.run_q('traced', 'copy', '--all', '--area', 'market')
        self.run_q('join', a, b)
        self.run_q('cut', a, '--box', 740, 690, 750, 710)
        self.run_q('straighten', c)
        self.run_q('move', d, '--dy', 5)
        rows = {r['id']: r['status'] for r in self.json_q('diff', '--traced')['lines']}
        self.assertTrue(rows[a].startswith('cut into 2'), rows)
        self.assertTrue(rows[b].startswith('joined into'), rows)
        self.assertEqual((rows[c], rows[d]), ('as traced', 'moved 5 px'))
        os.makedirs(self.path('previous'), exist_ok=True)
        shutil.copyfile(self.path('walls.svg'), self.path('previous', 'walls.svg'))
        a2 = trace('walls.svg', 1)[0]                                      # a retrace changes a's end, so its id
        self.assertNotEqual(a, a2)
        self.run_q('traced', 'remap')
        ids = {it.id for it in self.doc().items}
        self.assertTrue({f'{a2}.1', f'{a2}.2', c, d} <= ids, ids)

    def test_join_keeps_what_a_retrace_changed(self):
        """Review of #65: a joined piece marked gone became a plain data-joined, and the next remap followed the new wall
        under its id; the second piece's data-joined-gone was dropped."""
        self.add(f'<path id="wall-t00001" {W} data-trace="L0" data-h="1.00" data-joined-gone="wall-t0000a@1.00" '
                 'd="M1300,300 L1400,300"/>',
                 f'<path id="wall-t00002.1" {W} data-trace="L0" data-h="1.00" data-trace-gone="1" '
                 'data-joined="wall-t0000b" data-joined-gone="wall-t0000c@2.00 wall-t0000a@1.00" d="M1400,300 L1500,300"/>',
                 f'<path id="wall-t00003" {W} data-trace-gone="1" d="M1500,300 L1600,300"/>')
        attrs = lambda i: tuple(self.doc().by_id[i].get(k) for k in ('data-joined', 'data-joined-gone', 'data-trace-gone'))
        self.run_q('join', 'wall-t00001', 'wall-t00002.1')
        self.assertEqual(attrs('wall-t00001'),
                         ('wall-t0000b', 'wall-t0000a@1.00 wall-t00002.1@1.00 wall-t0000c@2.00', None))
        self.run_q('join', 'wall-t00001', 'wall-t00003')                    # no data-h: no height
        self.assertTrue(attrs('wall-t00001')[1].endswith(' wall-t00003'))
        # a new wall at another height under the gone id is nobody's, and a remap leaves it so
        wall = lambda i, h, d: f'<path id="{i}" data-trace="L0" data-h="{h}" d="{d}"/>'
        head = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048"><g id="walls-L0">'
        one, two = wall('wall-t00001', '1.00', 'M1300,300 L1400,300'), 'M1400,300 L1500,300'
        os.makedirs(self.path('previous'), exist_ok=True)
        for name, h in (('previous/walls.svg', '9.00'), ('walls.svg', '9.40')):
            with open(self.path(name), 'w') as fh:
                fh.write(f'{head}{one}{wall("wall-t00002", h, two)}</g></svg>')
        before = attrs('wall-t00001')
        status = lambda: {r['id']: r['status'] for r in self.json_q('traced', 'list')['lines']}['wall-t00002']
        self.assertEqual(status(), 'unused')
        self.run_q('traced', 'remap')
        self.assertEqual((attrs('wall-t00001'), status()), (before, 'unused'))

    def test_the_other_edits_keep_what_a_retrace_changed(self):
        self.add(f'<path id="wall-t00001" {W} data-trace="L0" data-h="1.00" data-joined="wall-t0000b" '
                 'data-joined-gone="wall-t0000a@1.00" data-trace-gone="1" d="M150,430 L350,430"/>')
        want = ('wall-t0000b', 'wall-t0000a@1.00', '1')

        def kept(n):
            els = [el for i, el in self.doc().by_id.items() if i.startswith('wall-t00001')]
            self.assertEqual(len(els), n)
            for el in els:
                self.assertEqual(tuple(el.get(k) for k in ('data-joined', 'data-joined-gone', 'data-trace-gone')), want)
        self.run_q('move', 'wall-t00001', '--dy', 5)
        kept(1)
        self.run_q('straighten', 'wall-t00001')
        kept(1)
        self.run_q('split-hidden', 'wall-t00001')                           # under floor-2 from x 200 to 300
        kept(3)
        self.run_q('cut', 'wall-t00001.1', '--box', 165, 430, 175, 440)
        kept(4)

    def test_a_line_closed_by_a_straight_piece(self):
        """The points stay, only the closing piece is new: written, and shown by diff."""
        for xml in (f'<path id="wall-32" {W} d="M1300,300 L1400,300 L1400,400"/>',
                    f'<polyline id="wall-33" {W} points="1300,600 1400,600 1400,700"/>',
                    '<path id="floor-34" data-layer="interiors" class="rm-s-detail" d="M1300,800 L1400,800 L1400,900"/>'):
            self.add(xml)
            ident = xml.split('"')[1]
            out = self.json_q('join', ident, ident, '--gap', 200)
            self.assertTrue(out['changed'], ident)
            self.assertEqual(out['diff']['changed'][0]['changes'][0]['closed'], [0, 1])
            self.assertEqual([c for _, c in self.doc().item(ident).rings], [True])
        shutil.copyfile(self.out, self.path('closed.svg'))
        self.run_q('set', 'wall-32', 'd=M1300,300 L1400,300 L1400,400')
        self.assertIn('closed subpaths 0 -> 1', self.run_q('diff', self.out, 'closed.svg'))


class SnapTests(EditFolder):
    def setUp(self):
        super().setUp()
        self.add(f'<path id="wall-40" {W} d="M1300,1000 L1400,1000"/>',      # T: ends 4 px short of wall-41
                 f'<path id="wall-41" {W} d="M1404,900 L1404,1100"/>',
                 f'<path id="wall-42" {W} d="M1300,1200 L1400,1200"/>',      # two faces of a wall
                 f'<path id="wall-43" {W} d="M1300,1205 L1400,1205"/>',
                 f'<path id="wall-44" {W} d="M1500,1600.5 L1602,1600.5"/>',  # either side of the door _6t8
                 f'<path id="wall-45" {W} d="M1608,1600.5 L1700,1600.5"/>')

    def test_lists_then_moves(self):
        was = self.read()
        rows = {(r['from'], r['to']): r for r in self.json_q('snap')['ends']}
        self.assertEqual(self.read(), was)                                   # a list writes nothing
        self.assertEqual(rows[('wall-6', 'wall-5')]['how'], 'corner')
        self.assertEqual((rows[('wall-40', 'wall-41')]['how'], rows[('wall-40', 'wall-41')]['meet']), ('onto', [1404, 1000]))
        self.assertEqual(rows[('wall-43', 'wall-42')]['how'], 'beside')
        self.assertEqual(rows[('wall-45', 'wall-44')]['how'], 'door _6t8')
        out = self.run_q('snap', '--apply')
        self.assertIn('5 near ends within 6.4 px, 2 to snap', out)
        self.assertEqual(self.coords('wall-5'), [[(700, 300), (764, 300)]])
        self.assertEqual(self.coords('wall-6'), [[(764, 300), (764, 360)]])
        self.assertEqual(self.coords('wall-40'), [[(1300, 1000), (1404, 1000)]])
        self.assertEqual(self.coords('wall-42'), [[(1300, 1200), (1400, 1200)]])
        self.assertEqual(self.coords('wall-44'), [[(1500, 1600.5), (1602, 1600.5)]])
        self.assertFalse([r for r in self.json_q('snap')['ends'] if r['meet']])       # nothing left to snap

    def test_snaps_to_whole_px(self):
        self.add(f'<path id="wall-46" {W} d="M900,900 L903.4,950.2"/>', f'<path id="wall-47" {W} d="M907,952 L960,952"/>',
                 f'<path id="wall-48" {W} d="M900,1300 L950,1300"/>', f'<path id="wall-49" {W} d="M953.43,1250 L953.43,1350"/>')
        rows = {r['from']: r for r in self.json_q('snap', '--apply')['ends']}
        meet = next(r['meet'] for r in rows.values() if 'wall-46' in (r['from'], r['to']))
        self.assertEqual(meet, [int(v) for v in meet])
        self.assertEqual(rows['wall-48']['meet'], [953.4, 1300])            # a whole px would leave a gap

    def test_box_and_gap(self):
        self.assertEqual([r['from'] for r in self.json_q('snap', '--box', 1390, 990, 1410, 1010)['ends']], ['wall-40'])
        self.assertEqual(self.json_q('snap', '--box', 1390, 990, 1410, 1010, '--gap', 2)['ends'], [])


class SplitHiddenTests(EditFolder):
    def layers(self):
        return {it.id: it.layer for it in self.doc().items if it.layer.startswith('walls')}

    def test_traced_lines_by_their_level_and_hand_lines_by_name(self):
        out = self.json_q('split-hidden')
        got = self.layers()
        self.assertEqual([got[f'wall-tabc12.{k}'] for k in (1, 2, 3)], ['walls', 'walls-hidden', 'walls'])
        self.assertEqual(self.coords('wall-tabc12.2'), [[(200, 450), (300, 450)]])
        self.assertEqual(self.doc().by_id['wall-tabc12.2'].get('data-trace'), 'L0')
        self.assertEqual(got['wall-tabc14'], 'walls-hidden')                 # all of it: the id stays
        self.assertEqual(got['wall-tabc13'], 'walls')                        # traced on the upper floor itself
        self.assertEqual(got['wall-tabc15'], 'walls')                        # along the deck's edge
        self.assertEqual(out['by_hand'], ['wall-9'])
        self.run_q('split-hidden', 'wall-9', '--under', 'L1')
        got = self.layers()
        self.assertEqual([got[f'wall-9.{k}'] for k in (1, 2, 3)], ['walls', 'walls-hidden', 'walls'])

    def test_wrong(self):
        self.assertIn('--under L2', self.refused('split-hidden', '--under', 'L2'))
        self.assertIn('not on the layer walls', self.refused('split-hidden', 'floor-7'))


    def test_subpaths_not_cut_stay_together(self):
        self.add(f'<path id="wall-56" {W} data-trace="L0" d="M150,430 L350,430 M0,0 L50,0 M0,9 L50,9 M220,440 L280,440"/>')
        self.run_q('split-hidden', 'wall-56')
        got = {it.id: (it.layer, len(it.rings)) for it in self.doc().items if (it.id or '').startswith('wall-56')}
        self.assertEqual(got, {'wall-56.1': ('walls', 1), 'wall-56.2': ('walls-hidden', 1), 'wall-56.3': ('walls', 1),
                               'wall-56.4': ('walls', 2), 'wall-56.5': ('walls-hidden', 1)})


class IdTests(EditFolder):
    def test_nextid(self):
        self.assertEqual(self.run_q('nextid', 'wall'), 'wall-10\n')
        self.assertEqual(self.json_q('nextid', 'floor', '-n', 2)['ids'], ['floor-8', 'floor-9'])
        self.run_q('rm', 'wall-9')
        self.assertEqual(self.run_q('nextid', 'ledge'), 'ledge-10\n')       # still in the placed drawing: not used again
        os.makedirs(self.path('previous', 'r1'))
        with open(self.path('previous', 'r1', 'drawing.svg'), 'w') as fh:
            fh.write(DRAWING.replace('wall-9"', 'wall-50.2" data-joined="ledge-77"'))
        self.assertEqual(self.run_q('nextid', 'wall'), 'wall-78\n')

    def test_auto_in_add(self):
        out = self.json_q('add', 'market', f'<path id="auto" {W} d="M0,0 L9,9"/><path id="ledge-auto" {W} d="M0,0 L9,9"/>'
                          '<path id="auto" class="rm-f-floor_built" d="M0,0 L9,9 L0,9 Z"/><path id="wall-60" d="M0,0 L1,1"/>'
                          '<path id="auto" data-layer="interiors" class="rm-s-detail" d="M0,0 L9,9"/>')
        self.assertEqual(out['added'], ['wall-61', 'ledge-62', 'floor-8', 'wall-60', 'floor-9'])


class NumberTests(EditFolder):
    def test_nan_and_inf_are_refused(self):
        for args in (('cut', 'wall-2', '--box', 'nan', 0, 1, 1), ('cut', 'wall-2', '--door', '_6t6', '--band', 'inf'),
                     ('move', 'wall-2', '--dx', 'nan'), ('move', 'wall-2', '--point', 0, 'inf', 1), ('snap', '--gap', 'inf'),
                     ('move', 'wall-2', '--point', 'nan', 1, 1), ('straighten', 'wall-4', '--tol', 'nan'),
                     ('join', 'wall-5', 'wall-6', '--gap', 'nan'), ('split-hidden', '--box', 0, 0, 1, '-inf')):
            self.assertIn('is not a number of px', self.refused(*args), args)
        self.assertIn('0 px or more', self.refused('snap', '--gap', -1))


class AloneTests(EditFolder):
    def test_without_svgedit_any_arguments_get_the_message(self):
        """A sandbox with svgq.py but no svgedit.py says so for each command, whatever follows it."""
        shutil.copyfile(os.path.join(REPO, 'tools', 'mapgen', 'agent', 'svgq.py'), self.path('svgq.py'))
        was = self.read()
        for args in (('cut', 'wall-2', '--box', '1', '2', '3', '4'), ('path',), ('move', 'wall-2', '--dx', '-5'),
                     ('straighten', '-h'), ('join', 'wall-5', 'wall-6', '--json'), ('snap', '--apply'),
                     ('split-hidden', '--under', 'L1'), ('nextid', 'wall')):
            r = subprocess.run([sys.executable, self.path('svgq.py'), *args], capture_output=True, text=True)
            self.assertEqual((r.returncode, r.stderr.strip()), (
                2, f'svgq {args[0]}: svgedit.py is not beside {self.dir}: this sandbox has no `svgq {args[0]}`'), args)
        r = subprocess.run([sys.executable, self.path('svgq.py'), 'add', 'market', f'<path id="auto" {W} d="M0,0 L9,9"/>'],
                           capture_output=True, text=True)
        self.assertEqual((r.returncode, 'svgedit.py is not beside' in r.stderr), (2, True))
        self.assertEqual(self.read(), was)


class CommittedDrawingTests(unittest.TestCase):
    """The helpers on finished maps, dry: their drawings as one commit has them, not as they are now."""
    AT = 'e51c58e2'

    def test_every_line_reads_and_writes_the_same(self):
        for z in (230, 235, 245, 246):
            folder = committed(self.AT, f'zones/{z}/0', ['drawing.svg'])
            if folder is None:
                self.skipTest(f'commit {self.AT} is not in this clone')
            self.addCleanup(shutil.rmtree, folder)
            d = Q.Doc(os.path.join(folder, 'drawing.svg'))
            for it in list(d.items):
                was = it.geom
                E.write(it.el, E.subpaths(it.el))
                now = shapely.union_all([g for g in (Q.line_of(p, c) for p, c, _ in Q.element_rings(it.el)) if g])
                self.assertLess(shapely.union_all(it.lines).hausdorff_distance(now), 0.3, f'{z} {it.id} {was.bounds}')


if __name__ == '__main__':
    unittest.main()
