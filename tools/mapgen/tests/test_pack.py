"""The packs to download (pack.py) and the SVG without pictures (plainsvg.py), SPEC 61."""
import contextlib
import glob
import io
import json
import os
import tempfile
import unittest
import zipfile
from unittest import mock

from lxml import etree
from PIL import Image

from tools import zonedata
from tools.addon import packsjson
from tools.addon.rules import Atlas
from tools.mapgen import pack, plainsvg, targets, title
from tools.mapgen.downloads import FONTS
from tools.mapgen.tests.test_compose import HAVE_RSVG, REPO

SVG = 'xmlns="http://www.w3.org/2000/svg"'
COMMIT = '1234567890' * 4


def setUpModule():
    before = os.getcwd()
    os.chdir(REPO)
    unittest.addModuleCleanup(os.chdir, before)


def png(colours):
    """A PNG of 8 by 8 px: these colours in columns of the same width."""
    im = Image.new('RGBA', (8, 8))
    for x in range(8):
        for y in range(8):
            im.putpixel((x, y), colours[x * len(colours) // 8])
    out = io.BytesIO()
    im.save(out, 'PNG')
    return out.getvalue()


class Names(unittest.TestCase):
    def test_a_file_is_called_as_the_title_says(self):
        def name(zone, several=True, **own):
            return pack.file_of({'name': zone}, {'id': 0, **own}, several)
        self.assertEqual(name('West Ronfaure', False, visual_id=1), 'West Ronfaure')
        self.assertEqual(name('Castle Oztroja', visual_id=7, name=None), 'Castle Oztroja - Map 7')
        self.assertEqual(name('Ferry', name='Lower Deck'), 'Ferry - Lower Deck')
        self.assertEqual(name('Mine Shaft #2716', visual_id=2, name='Arena'), 'Mine Shaft 2716 - Map 2 - Arena')
        self.assertEqual(name('What: a/b?..', False), 'What ab')

    def test_every_finished_map_has_a_file_of_its_own(self):
        files = pack.files_of(title.finished())
        self.assertEqual(len({f.casefold() for f in files.values()}), len(title.finished()))
        self.assertFalse([f for f in files.values() if set(f) & set('<>:"/\\|?*#') or f != f.strip(' .') or not f.isascii()])

    def test_two_maps_with_one_name_stop_it(self):
        with mock.patch.object(pack, 'file_of', side_effect=['Norg', 'norg']), self.assertRaisesRegex(SystemExit, '252/0 and 230/0 would both be called'):
            pack.files_of(['252/0', '230/0'])


class Parts(unittest.TestCase):
    def test_each_region_of_the_world_is_in_one_zip(self):
        for kind, parts in pack.PARTS.items():
            named = [r for some in parts.values() for r in some]
            self.assertEqual(sorted(named), sorted(r['label'] for r in zonedata.world()['regions']), kind)
        keys = title.finished()
        self.assertEqual(sorted(k for some in pack.parts_of('png', keys).values() for k in some), sorted(keys))
        self.assertEqual(pack.parts_of('svg', keys), {'': keys})

    def test_a_region_that_no_zip_has_stops_it(self):
        with mock.patch.object(pack, 'regions', return_value={100: 'The Moon'}), self.assertRaisesRegex(SystemExit, '100/0: the region The Moon has no zip'):
            pack.parts_of('png', ['100/0'])

    def test_the_list_has_the_maps_without_a_file_too(self):
        files = pack.files_of(['19/0', '19/101'])
        rows = [line.split('  ') for line in pack.listed('png', files, {'a.zip': list(files)}).splitlines()]
        rows = [[v.strip() for v in r if v] for r in rows]
        self.assertIn(['Spire of Dem - Map 2 - Arena.png', 'Spire of Dem', '19', '2', '101'], rows)
        self.assertIn(['Spire of Dem - Map 2 - Arena.png', 'Spire of Mea', '21', '2', '101'], rows)       # same_as 19/101
        self.assertNotIn('In a.zip:', pack.listed('png', files, {'a.zip': list(files)}))

    def test_the_list_has_them_of_every_zone(self):
        """Also of zones without markers and exits of their own, such as the airships."""
        homes = {}
        for path in glob.glob('zones/*/zone.json'):
            with open(path, encoding='utf-8') as fh:
                doc = json.load(fh)
            homes |= {f'{doc["zone"]}/{m["id"]}': home for m in doc['maps'] if (home := m.get('same_as') or m.get('part_of'))}
        files = pack.files_of(title.finished())
        self.assertEqual(dict(pack.shared(files)), {key: home for key, home in homes.items() if home in files})
        self.assertEqual(homes['224/0'], '223/0')


class PlainSvg(unittest.TestCase):
    def made(self, key):
        target = {**targets.load(pack.TARGET), **pack.KINDS['svg']}
        _, n, data = targets.compose(os.path.join('zones', *key.split('/'), 'map.svg'), target, targets.Icons(target, '.'), Atlas('.'), '.')
        return etree.fromstring(data, etree.XMLParser(huge_tree=True)), n

    def test_a_link_or_a_picture_stops_it(self):
        good = f'<svg {SVG}><style>@font-face{{src:url(\'../fonts/a.ttf\')}}</style><path id="a"/><use href="#a" clip-path="url(#a)"/></svg>'
        plainsvg.check(good.encode())
        for body, says in (('<image id="p" href="#a"/>', '<image>'), ('<g id="p"><use href="other.svg"/></g>', 'p has a link to other.svg'),
                           ('<g id="p" fill="url(http://a.b/c)"/>', 'a link to url'), ('<style>@import "a.css"</style>', 'its style has @import'),
                           ("<style>a{src:url('../a.ttf')}</style>", 'its style has url'), ('<g id="p" style="fill:url(data:x)"/>', 'a link to'),
                           ('<use href="#gone"/>', 'points at gone'), ('<filter id="p"><feImage/></filter>', '<feImage>')):
            with self.subTest(body), self.assertRaisesRegex(plainsvg.Picture, says):
                plainsvg.check(f'<svg {SVG}>{body}</svg>'.encode())

    def test_a_marker_is_traced_in_its_colours(self):
        red, blue = (200, 10, 10, 255), (10, 10, 200, 255)
        root = etree.fromstring(f'<svg {SVG}>{plainsvg.traced(png([red, blue, (0, 0, 0, 0)]))}</svg>')
        fills = {tuple(int(e.get('fill')[i:i + 2], 16) for i in (1, 3, 5)) for e in root.iter('{*}path')}
        for want in (red, blue):
            self.assertLess(min(max(abs(a - b) for a, b in zip(want, f)) for f in fills), 12)
        self.assertFalse([e for e in root.iter() if etree.QName(e).localname not in ('svg', 'g', 'path')])

    def test_a_finished_map_has_shapes_and_text_only(self):
        root, n = self.made('103/0')                 # a sea, whose name has paper round it, a Maw and a vortex
        plainsvg.check(etree.tostring(root))
        ids = {e.get('id'): e for e in root.iter() if isinstance(e.tag, str) and e.get('id')}
        self.assertEqual((n, [e.tag for e in ids['markers']]), (2, [f'{plainsvg.SVG}use'] * 2))
        self.assertIn('Gustav', ' '.join(''.join(t.itertext()) for t in root.iter('{*}text')))
        self.assertIn('paper.fill', ids)             # the plain background
        self.assertNotIn('texture', ids)
        self.assertEqual([e.get('href') for e in ids['paper-round']], ['#labels.on-tint'])
        layers = [g.get('id') for g in root]
        self.assertLess(layers.index('shading'), layers.index('paper-round'))
        self.assertLess(layers.index('paper-round'), layers.index('walls'))        # no line is under it
        style = next(root.iter('{*}style')).text
        self.assertEqual(style.count("url('../fonts/"), len(FONTS))

    def test_a_banner_keeps_its_wear_and_its_paper(self):
        root, _ = self.made('24/0')
        self.assertTrue([m for m in root.iter('{*}mask') if 'tavnazia-wear' in m.get('id') and next(m.iter('{*}path'), None) is not None])
        root, _ = self.made('110/0')                 # its banner lies partly on water
        self.assertIn('#banner', [e.get('href') for e in root.iter('{*}use') if (e.get('id') or '').startswith('paper-round')])


class Build(unittest.TestCase):
    def setUp(self):
        self.out = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(mock.patch.object(pack, 'clean_commit', return_value=COMMIT))
        self.enterContext(mock.patch.object(pack, 'git', return_value='1767225600'))
        self.enterContext(mock.patch.object(pack, 'map_data', return_value='7'))

    def run_it(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as said:
            pack.main([*args, '--out', self.out, '--jobs', '2'])
        return said.getvalue()

    def test_an_svg_pack_of_two_maps(self):
        self.run_it('svg', '33/0', '151/1')
        entry, = packsjson.read(self.out)
        name = 'remapster-maps-svg-7-trial.zip'
        self.assertEqual({k: entry[k] for k in ('name', 'kind', 'maps', 'commit', 'trial')}, {'name': name, 'kind': 'svg', 'maps': 2, 'commit': COMMIT, 'trial': True})
        self.assertEqual(sorted(os.listdir(self.out)), ['packs.json', name])
        with zipfile.ZipFile(os.path.join(self.out, name)) as z:
            files = {n.removeprefix('remapster-maps-svg/'): z.read(n) for n in z.namelist()}
        self.assertEqual({n for n in files if n.startswith('maps/')}, {"maps/Al'Taieu.svg", 'maps/Castle Oztroja - Map 1.svg'})
        self.assertEqual({n for n in files if '/' not in n}, {'README.txt', 'MAPS.txt', 'ART-LICENCE.txt'})
        self.assertEqual({n for n in files if n.startswith('fonts/')}, {'fonts/CrimsonPro.ttf', 'fonts/CrimsonPro-Italic.ttf', 'fonts/UncialAntiqua-Regular.ttf', *(f'fonts/{n}' for n in pack.FONT_LICENCES)})
        for *_, font in plainsvg.FACES:
            self.assertIn(f"url('../fonts/{font}')", files["maps/Al'Taieu.svg"].decode())
            self.assertIn(f'fonts/{font}', files)
        self.assertIn(f'map data 7 (commit {COMMIT[:9]})'.encode(), files['README.txt'])
        before = entry['sha256']
        self.run_it('svg', '33/0', '151/1')
        self.assertEqual(packsjson.read(self.out)[0]['sha256'], before)             # the same commit gives the same bytes

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_a_png_pack_is_split_and_has_all_colours(self):
        self.run_it('png', '33/0', '100/0')
        names = {p['name']: p['maps'] for p in packsjson.read(self.out)}
        self.assertEqual(names, {'remapster-maps-png-7-islands-travel-trial.zip': 1, 'remapster-maps-png-7-quon-mindartia-trial.zip': 1})
        read = {}
        for name in names:
            with zipfile.ZipFile(os.path.join(self.out, name)) as z:
                read |= {n: z.read(n) for n in z.namelist()}
                self.assertIn('West Ronfaure.png', z.read('remapster-maps-png/MAPS.txt').decode())        # the same list in each
        with Image.open(io.BytesIO(read["remapster-maps-png/maps/Al'Taieu.png"])) as im:
            self.assertEqual((im.mode, im.size), ('RGBA', (2048, 2048)))
            self.assertGreater(len(im.getcolors(1 << 22)), 10000)

    def test_a_map_that_fails_leaves_no_pack(self):
        with mock.patch.object(pack.targets, 'compose', side_effect=ValueError('torn apart')), \
                mock.patch.object(pack, 'ProcessPoolExecutor', lambda jobs, initializer, initargs: Here(initializer, initargs)):
            with self.assertRaisesRegex(SystemExit, 'No pack: 2 of 2 maps are wrong'):
                self.run_it('svg', '33/0', '151/1')
        self.assertEqual(os.listdir(self.out), [])

    def test_a_zip_too_large_for_github_stops_it(self):
        with mock.patch.object(pack, 'LIMIT', 1000), self.assertRaisesRegex(SystemExit, 'GitHub takes 2 at most'):
            self.run_it('svg', '151/1')
        self.assertEqual(os.listdir(self.out), [])

    def test_a_picture_with_few_colours_is_no_map_of_the_png_pack(self):
        for mode, size, good in (('RGB', 2048, True), ('RGBA', 2048, True), ('P', 2048, False), ('RGB', 1024, False)):
            out = io.BytesIO()
            Image.new(mode, (size, size)).save(out, 'PNG')
            with self.subTest(mode=mode, size=size), contextlib.nullcontext() if good else self.assertRaises(ValueError):
                pack.check('png', out.getvalue())


class Here:
    """Stands in for the pool of processes: all in this one, so that a mock counts there too."""
    def __init__(self, initializer, initargs):
        with mock.patch.object(pack.os, 'nice', return_value=0):
            initializer(*initargs)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        pass

    map = staticmethod(map)


if __name__ == '__main__':
    unittest.main()
