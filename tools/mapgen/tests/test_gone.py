"""gone: what the last generated map on origin/master had that the new map has nothing near (SPEC 27)."""
import json
import os
import shutil
import subprocess
import tempfile
import unittest

from PIL import Image

from tools.mapgen import gone as G
from tools.mapgen import osys, sandbox

HAVE_RSVG = shutil.which('rsvg-convert') is not None
HAVE_GIT = shutil.which('git') is not None

# A composed map in map units (px / 4): a river (x 400-560 px) under a bridge, a wall with a detail line 8 px
# beside it, and a wall that moves 4 px in the new map.
HEAD = ('<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 512 512"><defs><style>'
        '.rm-f-paper{fill:#ecd49a}.rm-f-water_city{fill:#c6b082}.rm-f-floor_built{fill:#f6ecd0}'
        '.rm-m-wall_built{fill:none;stroke:#432206;stroke-width:0.75}.rm-m-detail{fill:none;stroke:#7e522e;'
        'stroke-width:0.375}.rm-m-grid{fill:none;stroke:#ae8259;stroke-width:0.5}</style></defs>')
PAPER = '<g id="paper"><rect id="paper.fill" class="rm-f-paper" x="0" y="0" width="512" height="512"/></g>'
RIVER = '<path id="water.river" class="rm-f-water_city" d="M100,0 L140,0 L140,512 L100,512 Z"/>'
BRIDGE = ('<path id="floor-bridge" class="rm-f-floor_built" d="M90,200 L150,200 L150,210 L90,210 Z"/>',
          '<path id="rail-n" class="rm-m-wall_built" d="M90,200 L150,200"/>')
CORNICE = '<path id="cornice" class="rm-m-detail" d="M200,298 L300,298"/>'


def svg(water='', terrain='', walls='', decor='', hand=''):
    return (f'{HEAD}{PAPER}<g id="water"><g id="water.gen">{water}</g></g>'
            f'<g id="terrain"><g id="terrain.gen">{terrain}</g></g>'
            f'<g id="walls"><g id="walls.gen">{walls}</g><g id="walls.art">{hand}</g></g>'
            f'<g id="decorations"><g id="decorations.gen">{decor}</g></g>'
            '<g id="grid"><path class="rm-m-grid" d="M0,100 L512,100"/></g></svg>\n')


def wall(i, d):
    return f'<path id="{i}" class="rm-m-wall_built" d="{d}"/>'


OLD = svg(RIVER, BRIDGE[0], BRIDGE[1] + wall('wall-a', 'M300,100 L300,200') + wall('wall-b', 'M200,300 L300,300'),
          CORNICE)
NEW = svg(RIVER, '', wall('wall-a', 'M301,100 L301,200') + wall('wall-b', 'M200,300 L300,300') +
          wall('wall-new', 'M400,400 L480,400'))


def labels(*names):
    return json.dumps({'units': 'px', 'labels': [{'id': i, 'anchor': {'map': at}, 'label': {'text': t}}
                                                 for i, t, at in names]})


def ids(found):
    return sorted(q.id for p in found for q in p.pieces)


class GoneTests(unittest.TestCase):

    def test_lost_bridge_and_outer_line_listed_moved_and_added_not(self):
        found = G.compare(OLD, None, NEW, None)
        self.assertEqual(ids(found), ['cornice', 'floor-bridge', 'rail-n'])
        self.assertEqual([p.size for p in found], sorted((p.size for p in found), reverse=True))
        bridge = next(p for p in found if 'rail-n' in [q.id for q in p.pieces])
        self.assertEqual(len(bridge.pieces), 2)            # the rail and the deck are one place
        x0, y0, x1, y1 = bridge.box
        self.assertTrue(360 <= x0 < x1 <= 600 and 795 <= y0 < y1 <= 845, bridge.box)
        self.assertEqual(bridge.cell, G.cell_of((x0 + x1) / 2, (y0 + y1) / 2))
        deck = next(q for q in bridge.pieces if q.id == 'floor-bridge')
        self.assertLess(deck.size, 160)                   # only over the river: on land the paper covers it

    def test_nothing_gone(self):
        self.assertEqual(G.compare(OLD, None, OLD, None), [])
        self.assertIn('Nothing is gone.', G.text([], 'abc1234'))

    def test_a_light_line_redrawn_as_a_wall_in_its_place_is_not_gone(self):
        new = svg(walls=wall('wall-b', 'M200,300 L300,300') + wall('cornice', 'M200,298.5 L300,298.5'))
        old = svg(walls=wall('wall-b', 'M200,300 L300,300'), decor=CORNICE)
        self.assertEqual(G.compare(old, None, new, None), [])

    def test_a_pier_drawn_as_a_hole_in_the_water_is_still_land(self):
        bay = '<path id="water.bay" class="rm-f-water_city" fill-rule="evenodd" d="M0,0 L512,0 L512,512 L0,512 Z'
        old = svg(bay + '"/>', '<path id="floor-pier" class="rm-f-floor_built" d="M100,100 L130,100 L130,110 '
                               'L100,110 Z"/>')
        holed = svg(bay + ' M100,100 L130,100 L130,110 L100,110 Z"/>')
        self.assertEqual(G.compare(old, None, holed, None), [])
        self.assertEqual(ids(G.compare(old, None, svg(bay + '"/>'), None)), ['floor-pier'])     # now under water

    def test_short_pieces_and_small_moves_are_not_listed(self):
        old = svg(walls=wall('w', 'M100,100 L200,100'))
        self.assertEqual(G.compare(old, None, svg(walls=wall('w', 'M100,102 L200,102')), None), [])     # 8 px
        self.assertEqual(G.compare(old, None, svg(walls=wall('w', 'M100,100 L194,100')), None), [])     # 24 px
        self.assertEqual(ids(G.compare(old, None, svg(walls=wall('w', 'M100,100 L180,100')), None)), ['w'])

    def test_a_name_is_gone_only_when_its_words_are_not_on_the_map(self):
        old = labels(('place.a', 'Market', [1000, 1000]), ('bridge.x', 'Old  Bridge', [480, 820]))
        new = labels(('place.a', 'market', [1300, 1300]))
        found = G.compare(OLD, old, OLD, new)
        self.assertEqual([(q.kind, q.what) for p in found for q in p.pieces], [('name', 'Old Bridge')])
        self.assertIn('name "Old Bridge" (bridge.x)', G.text(found, 'abc1234'))

    def test_only_what_looks_different_is_kept(self):
        """Pieces under compose's water fade, say, look alike on both pictures: only names stay."""
        same = Image.new('RGB', (G.SIZE, G.SIZE), (240, 220, 160))
        old = labels(('bridge.x', 'Old Bridge', [480, 820]))
        found = G.compare(OLD, old, NEW, None, pics=(same, same))
        self.assertEqual(ids(found), ['bridge.x'])
        drawn = same.copy()
        drawn.paste((0, 0, 0), (360, 798, 600, 842))      # the bridge drawn on the old picture only
        self.assertEqual(ids(G.compare(OLD, None, NEW, None, pics=(drawn, same))), ['floor-bridge', 'rail-n'])

    def test_text_lists_the_largest_first_and_leaves_no_trace(self):
        found = G.compare(OLD, None, NEW, None)
        t = G.text(found, 'abc1234')
        self.assertIn('origin/master (commit abc1234)', t)
        self.assertLess(t.index('cornice'), t.index('rail-n'))
        self.assertIn('| 1 | ' + found[0].cell, t)
        self.assertIn('the game map', t)
        self.assertIsNone(sandbox.TRACES.search(t))

    def test_cell_of(self):
        self.assertEqual(G.cell_of(64, 64), 'A-1/a1')
        self.assertEqual(G.cell_of(1150, 590), 'I-5/b1')
        self.assertEqual(G.cell_of(5000, -5), 'O-1/d1')


class Log:
    def __init__(self, zone):
        self.zone, self.lines = zone, []

    def log(self, stage, t0, **counts):
        self.lines.append((stage, counts))


@unittest.skipUnless(HAVE_GIT, 'needs git')
class PlaceTests(unittest.TestCase):
    """place: the old map from git, never a file in the checkout, its hand work out."""

    def setUp(self):
        self.repo = tempfile.mkdtemp()
        self.addCleanup(osys.rmtree, self.repo)
        here = os.path.dirname(os.path.abspath(__file__))
        tokens = os.path.join(self.repo, 'assets', 'style')
        os.makedirs(tokens)
        shutil.copyfile(os.path.join(here, '..', '..', '..', 'assets', 'style', 'tokens.json'),
                        os.path.join(tokens, 'tokens.json'))
        self.zone = os.path.join(self.repo, 'zones', '9', '3')
        os.makedirs(self.zone)
        self.git('init', '-q', '-b', 'master')
        old = svg(RIVER, BRIDGE[0], BRIDGE[1], hand=wall('hand-line', 'M300,400 L400,400'))
        self.put('map.svg', old)
        self.put('labels.json', labels(('bridge.x', 'Old Bridge', [480, 820])))
        self.git('add', '-A')
        self.git('-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'old map')
        self.put('map.svg', svg(RIVER))           # the run's own, as the branch has it
        self.put('labels.json', labels())
        self.folder = os.path.join(self.repo, 'review-in')
        os.makedirs(self.folder)
        shutil.copyfile(os.path.join(self.zone, 'map.svg'), os.path.join(self.folder, 'map.svg'))

    def git(self, *args):
        subprocess.run(['git', '-C', self.repo, *args], check=True, capture_output=True)

    def put(self, name, text):
        with open(os.path.join(self.zone, name), 'w', encoding='utf-8') as fh:
            fh.write(text)

    def test_lists_what_the_map_on_the_ref_had(self):
        b = Log(self.zone)
        made = G.place(b, self.folder, self.repo, ref='master')
        with open(os.path.join(self.folder, G.MD), encoding='utf-8') as fh:
            t = fh.read()
        self.assertIn('rail-n', t)
        self.assertIn('floor-bridge', t)
        self.assertIn('"Old Bridge"', t)
        self.assertNotIn('hand-line', t)                  # hand work kept from an older map is no generated shape
        self.assertEqual(made[0], G.MD)
        if HAVE_RSVG:
            self.assertEqual(made, [G.MD, G.OVERVIEW, G.CLOSEUP])
            for name in made[1:]:
                with Image.open(os.path.join(self.folder, name)) as im:
                    self.assertEqual(im.format, 'WEBP')
        self.assertEqual(b.lines[-1][0], 'gone')

    def test_no_map_on_the_ref_no_list(self):
        b = Log(os.path.join(self.repo, 'zones', '9', '4'))
        self.assertEqual(G.place(b, self.folder, self.repo, ref='master'), [])
        self.assertFalse(os.path.exists(os.path.join(self.folder, G.MD)))
        self.assertEqual(G.place(Log(self.zone), self.folder, self.repo, ref='no-such-ref'), [])


if __name__ == '__main__':
    unittest.main()
