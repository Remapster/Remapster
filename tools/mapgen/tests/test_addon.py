"""The vector versions in map.svg (vectors.py) and the addon's files made from them (addon.py), SPEC 41."""
import contextlib
import io
import json
import os
import subprocess
import tempfile
import unittest
from unittest import mock

import numpy as np
from lxml import etree
from PIL import Image

from tools.mapgen import addon, cli, compose, edge, frame, sandbox, vectors as V, ximap_repo
from tools.mapgen.tests.test_compose import HAVE_RSVG, HEAD, REPO, TempRepo, by_id, decor, parse, street
from tools.mapgen.tests.test_ximap import load

Q = load(os.path.join(REPO, 'tools', 'mapgen', 'agent', 'svgq.py'), 'svgq')
SVG = V.SVG
# a field whose ground rises to the east, with a cliff in it, and a way past its exit
DRAWING = (HEAD + '<g id="floor-L0"><path id="floor.street" class="rm-f-floor_field" d="M20,20 L220,20 L220,120 L20,120 Z"/></g>'
           '<g id="context"><path class="rm-f-floor_field" d="M220,60 L300,60 L300,80 L220,80 Z"/></g>'
           '<g id="walls"><path id="wall.out" class="rm-m-wall" d="M220,60 L220,20 L20,20 L20,120 L220,120 L220,80"/>'
           '<path id="cliff" class="rm-m-wall" d="M150,20 L150,120"/><path id="wall.far" class="rm-m-wall" d="M230,58 L300,58"/></g></svg>')
SEA = '<path id="sea" class="rm-f-water" d="M0,300 L512,300 L512,512 L0,512 Z"/>'
THINGS = ('<path id="road" class="rm-f-road" d="M30,66 L220,66 L220,74 L30,74 Z"/><use id="oak" href="#rm-tree" x="100" y="90" width="11" height="13"/>'
          '<path id="farm" class="rm-f-vegetation" d="M90,80 L130,80 L130,110 L90,110 Z"/><path id="coast" class="rm-m-decoration" d="M150,300 L200,303 L260,299 L330,304 L400,300 L496,302"/>')
LABELS = [{'id': 'shop', 'type': 'building', 'anchor': {'map': [60, 50]}, 'label': {'text': 'Shop', 'offset': [40, 100], 'align': 'left'},
           'leader': {'points': [[10, 0]], 'shape': 'elbow', 'start': 'dot'}, 'note': 'brief: x'},
          {'id': 'sea', 'type': 'place', 'anchor': {'map': [190, 340]}, 'label': {'text': 'Mmmm\nMmmm'}, 'note': 'brief: x'},
          {'id': 'deep', 'type': 'sea', 'anchor': {'map': [330, 400]}, 'label': {'text': 'Sea\nof\nReeds', 'rotate': 10}, 'note': 'brief: x'}]
EXIT = {'id': 'exit:z1', 'type': 'exit', 'anchor': {'map': [305, 70]}, 'label': {'text': 'Way out', 'offset': [40, 0]},
        'arrow': {'angle': 0, 'gap': 2, 'length': 14}, 'source': {'kind': 'generated', 'rule': 'exit.zone_line'}}


def pixels(root):
    png = subprocess.run(['rsvg-convert', '-w', '1024', '-h', '1024'], input=etree.tostring(root), stdout=subprocess.PIPE, check=True).stdout
    return np.asarray(Image.open(io.BytesIO(png)).convert('RGB')).astype(int)


@unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
class AddonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo = cls.enterClassContext(TempRepo())
        cls.repo.ornaments({'format': 'remapster-ornaments/1', 'map': '900/0', 'generated': [EXIT], 'overrides': {}, 'manual': []})
        cls.repo.settings(hidden=['wall.far'])
        things = decor('', SEA).replace('<g id="decorations"/>', f'<g id="decorations">{THINGS}</g>')
        cls.b = cls.repo.bundle(DRAWING, {0: street(lambda x, y: (x - 20) / 20 + 8 * (x > 150))}, things, theme='field', labels=LABELS)
        cls.path = compose.build(cls.b, cls.repo.root)
        root = parse(cls.path)                        # what an editor adds by hand
        by_id(root, 'walls.art').append(etree.fromstring(f'<path xmlns="{SVG[1:-1]}" id="mine" class="rm-m-wall" d="M20,150 L60,150"/>'))
        by_id(root, 'labels.art').append(etree.fromstring(f'<text xmlns="{SVG[1:-1]}" class="rm-mt-area" x="30" y="180">By hand</text>'))
        etree.ElementTree(root).write(cls.path)
        cls.svg, cls.data = addon.build(cls.path)

    def changed(self, change):
        """The path of the map after `change(root)`."""
        root = parse(self.path)
        change(root)
        path = os.path.join(self.enterContext(tempfile.TemporaryDirectory()), 'map.svg')
        etree.ElementTree(root).write(path)
        return path

    def test_the_hidden_shapes_stand_for_every_picture_and_change_no_pixel(self):
        root = parse(self.path)
        groups = root.findall(f'.//{SVG}g[@data-for="addon"]')
        self.assertLessEqual({'ground.edge.vec', 'tone.light.vec', 'drops.vec', 'halo.vec', 'water.fade.vec', 'context.shade.0.vec', 'coast.vec', 'road.vec'},
                             {g.get('id') for g in groups})
        self.assertEqual({g.get('display') for g in groups}, {'none'})
        with_them = pixels(root)
        self.assertEqual(np.abs(with_them - pixels(V.without(root))).max(), 0)

    def test_the_addon_shows_what_the_map_shows(self):
        """Every shade, fade and soft edge: the map without its labels, leaders, the letters of the grid and the torn edge, and the addon's file."""
        root = edge.off(parse(self.path))
        for i in ('grid.letters', 'labels.glow', 'labels.text', 'labels.on-tint', 'agent:shop.leader'):
            by_id(root, i).getparent().remove(by_id(root, i))
        off = np.abs(pixels(root) - pixels(etree.fromstring(self.svg.encode()))).max(2)
        sea = np.zeros(off.shape, bool)
        sea[640:720, 300:460] = sea[700:900, 520:800] = True      # the paper round a label on a tint goes with the label
        self.assertGreater(off[sea].max(), 10)
        self.assertLess((off[~sea] > 8).mean(), 0.0005)
        self.assertLess(off[~sea].max(), 60)          # a line that is missing is far more

    def test_a_closed_wall_that_a_fade_cuts_stays_open_inside(self):
        """26/2: the shafts beside a way past an exit were full of ink."""
        with TempRepo() as repo:
            ring = '<path id="ring" class="rm-m-wall" d="M262,82 L302,82 L302,112 L262,112 Z"/>'
            path = compose.build(repo.bundle(DRAWING.replace('</g></svg>', ring + '</g></svg>'), {0: street(lambda x, y: (x - 20) / 20)}, theme='field'), repo.root)
            root = parse(path)
            self.assertEqual(by_id(root, 'ring').get('data-for'), 'png')                  # it was cut
            shown, there = pixels(etree.fromstring(addon.build(path)[0].encode())), pixels(root)
            self.assertLess(np.abs(shown - there)[2 * 88:2 * 106, 2 * 268:2 * 296].max(), 9)
            self.assertGreater(np.abs(there[2 * 97, 2 * 282] - there[2 * 97, 2 * 302]).max(), 60)

    def test_what_an_editor_hid_is_in_neither(self):
        """A wall that fades out past an exit is cut into shapes, and one that is hidden must not come back with them."""
        self.assertIsNone(by_id(parse(self.path), 'wall.far.vec'))
        self.assertGreater(pixels(etree.fromstring(self.svg.encode()))[114:118, 480:560, 0].min(), 180)

    def test_labels_and_leaders_are_data_and_the_rest_stays(self):
        root = etree.fromstring(self.svg.encode())
        self.assertIsNotNone(by_id(parse(self.path), 'grid.letters'))      # the addon draws letters of its own
        self.assertEqual([''.join(t.itertext()) for t in root.iter(f'{SVG}text')], ['By hand'])
        labels = {t['id']: t for t in self.data['labels']}
        self.assertEqual(set(labels), {'exit:z1', 'agent:shop', 'agent:sea', 'agent:deep'})
        deep = labels['agent:deep']                    # the name of a sea is drawn wider than its font (N-14)
        self.assertEqual(([n['text'] for n in deep['lines']], deep['wide'], deep['rotate']), (['SEA', 'OF', 'REEDS'], 1.7, 10))
        self.assertEqual({n['x'] for n in deep['lines']}, {330})
        name = by_id(parse(self.path), 'agent:deep')   # no space after the last letter: centred in every program that draws it
        self.assertEqual([[c.get('dx') for c in line] for line in name], [['3.6'] * 2, ['3.6'], ['3.6'] * 4])
        self.assertTrue(all(line.get('style') == 'letter-spacing:0' for line in name))
        self.assertNotIn('wide', labels['agent:sea'])
        self.assertEqual([n['text'] for n in labels['agent:sea']['lines']], ['Mmmm', 'Mmmm'])
        self.assertEqual({i: t['on_tint'] for i, t in labels.items()}, {'exit:z1': False, 'agent:shop': False, 'agent:sea': True, 'agent:deep': True})   # the sea's name has water of its own (S-05)
        self.assertTrue(labels['agent:shop']['style']['font-size'].endswith('px'))
        leader, = self.data['leaders']
        self.assertEqual((leader['label'], leader['points'][:2], leader['start']['r']), ('agent:shop', [[60, 50], [70, 50]], 0.6))
        self.assertEqual((leader['colour'], leader['width'], leader['opacity']), ('#6e4523', 0.5, 1))
        lines = [e.get('d') for e in root.iter(f'{SVG}path') if e.get('class') == 'rm-m-leader stroke-way_out']
        arrow = by_id(parse(self.path), 'exit:z1.arrow')[0].get('d')
        self.assertEqual(lines, [arrow])              # an arrow shows a direction on the map
        self.assertIn('M20,150 L60,150', self.svg)

    def test_the_files_say_their_format_and_where_positions_fall(self):
        self.assertEqual((self.data['format'], etree.fromstring(self.svg.encode()).get('data-format')), (addon.FORMAT, str(addon.FORMAT)))
        u, v = frame.project(self.b.frame(), 37.0, -12.0)
        d = self.data
        self.assertAlmostEqual(d['scale'] * 37 - d['off_x'], u)
        self.assertAlmostEqual(-d['scale'] * -12 - d['off_y'], v)
        self.assertEqual((d['zone'], d['map_id']), (1, 0))              # soup.frame's

    def test_every_colour_has_its_name(self):
        root = etree.fromstring(self.svg.encode())
        names = {c for e in root.iter() for c in (e.get('class') or '').split() if not c.startswith('rm-')}
        self.assertLessEqual({'fill-paper', 'fill-ground', 'fill-ground_edge', 'fill-road', 'fill-water', 'fill-tree', 'fill-grass', 'fill-light', 'stroke-wall',
                              'stroke-grid', 'stroke-way_out', 'shading', 'is-tree'}, names)
        self.assertTrue(any(n.startswith(('fill-ground-', 'fill-paper-')) for n in names), names)     # the way past the exit
        doc = V.Map(root)
        for e in root.iter(*V.DRAWN):
            up = [e, *e.iterancestors()]
            if any(a.tag in (f'{SVG}mask', f'{SVG}clipPath') for a in up):
                continue
            for key in ('fill', 'stroke'):
                own = next((a for a in up if doc.style(a, key)), None)
                if own is not None and (value := doc.style(own, key)) not in ('none', '#ffffff'):
                    self.assertRegex(own.get('class') or '', f'{key}-', f'{value} of {etree.tostring(e)[:200]}')

    def test_a_colour_of_an_editor_stays(self):
        root = etree.fromstring(addon.build(self.changed(lambda root: by_id(root, 'walls.art').append(
            etree.fromstring(f'<path xmlns="{SVG[1:-1]}" fill="#123456" d="M1,1 L9,9 L1,9 Z"/>'))))[0].encode())
        mine, = [e for e in root.iter(f'{SVG}path') if e.get('fill') == '#123456']
        self.assertIsNone(mine.get('class'))

    def test_it_stops_at_what_the_addon_cannot_draw(self):
        put = lambda text: lambda root: by_id(root, 'walls.art').append(etree.fromstring(text.replace(' ', f' xmlns="{SVG[1:-1]}" ', 1)))
        for change, says in ((put('<image width="5" height="5" href="data:image/png;base64,AAAA"/>'), 'a picture is left in walls.art'),
                             (put('<use href="#nowhere"/>'), 'points at nowhere'),
                             (lambda root: next(root.iter('{*}mapgen')).attrib.pop('vectors'), 'compose the map again')):
            with self.assertRaisesRegex(SystemExit, says):
                addon.build(self.changed(change))

    def test_a_file_that_is_cut_off_does_not_take_the_other_maps_with_it(self):
        with open(self.path, encoding='utf-8') as fh:
            whole = fh.read()
        out, cut = os.path.join(self.b.root, 'files'), os.path.join(self.b.root, 'cut.svg')
        with open(cut, 'w', encoding='utf-8') as fh:
            fh.write(whole[:len(whole) // 2])
        with contextlib.redirect_stdout(io.StringIO()) as said:
            self.assertEqual(addon.main([cut, self.path, '--out', out]), 1)
        self.assertIn(f'{cut}: XMLSyntaxError', said.getvalue())
        self.assertEqual(sorted(os.listdir(out)), ['1-0.json', '1-0.svg'])

    def composed(self, art=''):
        """What compose reports of a map whose last map.svg had `art` in walls.art: (compose.json's row, the line of a run)."""
        with TempRepo() as repo:
            b = repo.bundle(DRAWING, {0: street(lambda x, y: (x - 20) / 20)}, theme='field')
            ok, line = cli.final_compose(b)
            if art:
                path = os.path.join(b.zone, 'map.svg')
                root = parse(path)
                by_id(root, 'walls.art').append(etree.fromstring(art.replace(' ', f' xmlns="{SVG[1:-1]}" ', 1)))
                etree.ElementTree(root).write(path)
                ok, line = cli.final_compose(b)
                self.assertEqual(len(by_id(parse(path), 'walls.art')), 1)      # map.svg is there to look at
            self.assertTrue(ok)
            self.assertFalse(os.path.exists(os.path.join(repo.root, 'build', 'addon')))
            return b.read_json('compose', 'compose.json')['addon_problem'], line

    def test_compose_reports_what_the_addon_could_not_draw(self):
        problem, line = self.composed('<image width="5" height="5" href="data:image/png;base64,AAAA"/>')
        self.assertIn('a picture is left in walls.art', problem)
        self.assertIn(f'warning: the addon could not draw the map: {problem}', line)

    def test_compose_reports_nothing_of_a_good_map(self):
        problem, line = self.composed()
        self.assertIsNone(problem)
        self.assertNotIn('warning', line)

    def test_a_crash_of_the_check_is_reported_and_fails_nothing(self):
        with mock.patch('tools.mapgen.addon.build', side_effect=ValueError('odd')):
            problem, line = self.composed()
        self.assertIn('compose-addon crashed: ValueError: odd', problem)

    def test_one_bad_map_does_not_keep_the_others_from_being_made(self):
        old = self.changed(lambda root: next(root.iter('{*}mapgen')).attrib.pop('vectors'))
        with tempfile.TemporaryDirectory() as out, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(addon.main([old, self.path, '--out', out]), 1)
            self.assertEqual(sorted(os.listdir(out)), ['1-0.json', '1-0.svg'])
            with open(os.path.join(out, '1-0.json')) as fh:
                self.assertEqual(json.load(fh), self.data)

    def test_lines_end_at_the_grid_and_go_on_in_the_addon(self):
        """SPEC 44: outside the grid stand the bar and the letters. The sea goes on, and so does the coast in the addon."""
        line = lambda i, d, more='class="rm-m-decoration"': f'<path id="{i}" {more} d="{d}"/>'
        things = (line('shore', 'M150,300 L200,303 L260,299 L330,304 L400,300 L512,300') + line('inked', 'M100,0 L103,0 L103,60 L100,60 Z', 'class="rm-f-ink"')
                  + line('near', 'M15.6,200 L60,200') + line('inside', 'M40,220 L60,220') + line('moved', 'M0,0 L50,0', 'class="rm-m-decoration" transform="translate(5 230)"'))
        with TempRepo() as repo:
            repo.ornaments({'format': 'remapster-ornaments/1', 'map': '900/0', 'overrides': {}, 'manual': [],
                            'generated': [{**EXIT, 'anchor': {'map': [483, 70]}, 'label': {'text': 'Out', 'offset': [-20, 20]}}]})
            b = repo.bundle(DRAWING.replace('M150,20 L150,120', 'M150,120 L150,0'), {0: street(lambda x, y: (x - 20) / 20)},
                            decor('', SEA).replace('<g id="decorations"/>', f'<g id="decorations">{things}</g>'), theme='field')
            path = compose.build(b, repo.root)
            root, (svg, _) = edge.off(parse(path)), addon.build(path)
            made = b.read_json('compose', 'compose.json')
        cut = [e for e in root.iter(f'{SVG}path') if e.get('clip-path') == f'url(#{V.GRID_CLIP})']
        self.assertLessEqual({'shore', 'inked', 'cliff'}, {e.get('id') for e in cut})
        self.assertFalse({'near', 'inside', 'moved', 'sea'} & {e.get('id') for e in cut})
        self.assertEqual(made['ended_at_grid'], len(cut))
        self.assertTrue(by_id(root, 'shore').get('mask'))                      # it still fades with the sea
        self.assertFalse([e for g in root.iter(f'{SVG}g') if g.get('data-for') == 'addon' for e in g.iter() if e in cut])
        tip = max(x for ring, _ in compose.SR.element_rings(by_id(root, 'exit:z1.arrow')[1]) for x, _ in ring)
        self.assertEqual(tip, 496)
        self.assertNotIn(V.GRID_CLIP, svg)
        for e in list(root.iter(f'{SVG}g')):
            if e.get('id') == 'grid.letters':
                e.getparent().remove(e)
        ink = lambda px, x, y: px[2 * y - 8:2 * y + 8, 2 * x].sum(axis=1).min()     # 2 px a map unit
        for px, there in ((pixels(root), False), (pixels(etree.fromstring(svg.encode())), True)):
            self.assertLess(ink(px, 487, 300), 300)
            self.assertEqual(ink(px, 502, 300) < 450, there)

    def test_a_line_cut_under_a_wall_is_cut_at_the_grid_too(self):
        """passage.thin_under gave it a clip of its own."""
        root = etree.fromstring(f'<svg xmlns="{SVG[1:-1]}" viewBox="0 0 512 512"><defs><clipPath id="rm-clip-thin-1"><path d="M0,90 H300 V110 H0 Z"/></clipPath></defs>'
                                '<g id="walls"><g id="walls.gen"><path id="thin" class="rm-m-wall" stroke="#000" stroke-width="4" clip-path="url(#rm-clip-thin-1)" d="M0,100 H512"/></g></g></svg>')
        walls = lambda: etree.tostring(by_id(root, 'walls'))
        was = walls()
        self.assertEqual(compose.end_at_grid(root, compose.load_tokens(REPO)), 1)
        dark = lambda r: [int(x) for x in np.flatnonzero(np.diff(self.alpha(r)[200] > 0))]
        self.assertEqual(dark(root), [30, 599])                                # 15.75 to 300 map units, 2 px each
        addon.whole_lines(root)
        self.assertEqual(walls(), was)
        self.assertEqual(dark(root), [599])

    def alpha(self, root):
        png = subprocess.run(['rsvg-convert', '-w', '1024', '-h', '1024'], input=etree.tostring(root), stdout=subprocess.PIPE, check=True).stdout
        return np.asarray(Image.open(io.BytesIO(png)).convert('RGBA'))[..., 3]

    def test_the_tools_do_not_see_the_hidden_shapes(self):
        plain = self.changed(V.without)
        seen = lambda path: (len(Q.Doc(path).items), set(Q.Doc(path).by_id))
        self.assertEqual(seen(self.path), seen(plain))
        for text in (sandbox.without_hand_work(self.path)[0], ximap_repo.role_svg(self.path, [])):
            self.assertNotIn('data-for="addon"', text)

    def test_a_preview_has_none(self):
        """The agents compose one after every change, and nothing is made from it."""
        folder = os.path.join(self.b.root, 'agent-in')
        for part in ('out', 'preview'):
            os.makedirs(os.path.join(folder, part), exist_ok=True)
        with open(os.path.join(folder, 'out', 'drawing.svg'), 'w') as fh:
            fh.write(DRAWING)
        compose.build(self.b, self.repo.root, preview=True)
        self.assertFalse(parse(os.path.join(folder, 'preview', 'map.svg')).findall('.//*[@data-for]'))


if __name__ == '__main__':
    unittest.main()
