"""The packages: which licences count, and that nothing gets out that must not."""
import glob
import hashlib
import json
import os
import struct
import tempfile
import unittest
import zipfile
import zlib

import zstandard

from tools.addon import leaks, licences, package, sky
from tools.addon.rules import Stop

VERSION = '1.2.3-beta.4+abcdef012'
FIND = leaks.finder({'jo', 'josmith', 'Big-Computer'}, {'/data/work/checkout'})
SVG = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 8"><path d="M0 0h8v8z"/></svg>'


def png(side=24, more=b'', end=b'', hidden=b'', behind=b''):
    """A picture without a colour. `more`: another part of it, `end`: what comes after, `hidden`: after the last pixel, `behind`: after
    all that is compressed."""
    parts = [(b'IHDR', struct.pack('>IIBBBBB', side, side, 8, 6, 0, 0, 0)), *([(b'tEXt', more)] if more else []),
             (b'IDAT', zlib.compress((b'\0' + bytes(4 * side)) * side + hidden) + behind), (b'IEND', b'')]
    return b'\x89PNG\r\n\x1a\n' + b''.join(struct.pack('>I', len(d)) + n + d + struct.pack('>I', zlib.crc32(n + d)) for n, d in parts) + end


def jpg(more=b'', end=b''):
    """The parts of a JPEG, without a picture in them."""
    head = b'\xff\xe0\0\x10JFIF\0' + bytes(9)
    return b'\xff\xd8' + head + more + b'\xff\xc0\0\x03x\xff\xda\0\x03xpixels\xff\0' + end + b'\xff\xd9'


def dll(text=b'', debug=None):
    """The least that is a 32-bit DLL to the check, with one section."""
    entry = struct.pack('<IIHHIIII', 0, 0, 0, 0, debug, 0, 0, 0) if debug else b''
    section = entry.ljust(28, b'\0') + b'luaopen_remapster2\0expCreatePlugin\0' + VERSION.encode() + b'\0' + text
    optional = bytearray(224)
    struct.pack_into('<II', optional, 96 + 6 * 8, 0x1000 if debug else 0, len(entry))
    head = bytearray(b'MZ'.ljust(0x3C, b'\0') + struct.pack('<I', 0x40))
    head += b'PE\0\0' + struct.pack('<HHIIIHH', 0x14C, 1, 0, 0, 0, len(optional), 0) + optional
    head += b'.rdata\0\0' + struct.pack('<IIII', len(section), 0x1000, len(section), 512) + bytes(16)
    return bytes(head.ljust(512, b'\0')) + section


def packed(data):
    return zstandard.ZstdCompressor().compress(data)


class Licences(unittest.TestCase):
    def test_the_best_of_what_a_crate_offers(self):
        for expression, best in [('MIT', ['MIT']), ('Apache-2.0 OR MIT', ['MIT']), ('MIT/Apache-2.0', ['MIT']), ('Unlicense OR MIT', ['MIT']),
                                 ('(MIT OR Apache-2.0) AND Unicode-3.0', ['MIT', 'Unicode-3.0']), ('GPL-3.0-only OR Zlib', ['Zlib']),
                                 ('Apache-2.0 WITH LLVM-exception OR GPL-2.0', ['Apache-2.0'])]:
            self.assertEqual(licences.choose(expression), best, expression)
        for expression in ['GPL-3.0-only', 'MIT AND GPL-2.0', 'LGPL-2.1 OR MPL-2.0', 'Whatever']:
            self.assertIsNone(licences.choose(expression), expression)
        for expression in ['', None, '(MIT', 'MIT Zlib', 'MIT)']:
            with self.assertRaises(Stop):
                licences.choose(expression)

    def test_a_crate_without_a_text_stops_the_build(self):
        with tempfile.TemporaryDirectory() as folder:
            def write(name, text):
                with open(os.path.join(folder, name), 'w') as fh:
                    fh.write(text)
            write('README.md', 'MIT')
            write('COPYRIGHT', 'see the others')
            write('LICENSE-APACHE', 'apache')
            with self.assertRaises(Stop):
                licences.texts(folder, 'x', 'MIT OR Apache-2.0', ['MIT'])
            write('LICENSE-MIT', 'mit\n')
            self.assertEqual(licences.texts(folder, 'x', 'MIT OR Apache-2.0', ['MIT']), ['see the others', 'mit'])
            # One that the crate does not speak of is there for a reason. Of an AND each needs its text.
            with self.assertRaises(Stop):
                licences.texts(folder, 'x', 'MIT AND Unicode-3.0', ['MIT', 'Unicode-3.0'])
            write('LICENSE-UNICODE', 'unicode')
            self.assertEqual(licences.texts(folder, 'x', 'MIT/Apache-2.0', ['MIT']), ['see the others', 'mit', 'unicode'])
            self.assertEqual(len(licences.texts(folder, 'x', 'MIT AND Unicode-3.0', ['MIT', 'Unicode-3.0'])), 4)


class OurOwn(unittest.TestCase):
    def test_the_apache_license_is_word_for_word(self):
        # As https://www.apache.org/licenses/LICENSE-2.0.txt has it. Whoever changes a word has another licence.
        with open(os.path.join(leaks.REPO, package.OURS['LICENSE.txt']), encoding='utf-8') as fh:
            text = fh.read()
        self.assertEqual(hashlib.sha256(text.encode()).hexdigest(), 'cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')

    def test_who_made_it(self):
        for path in (package.OURS['NOTICE.txt'], package.OURS['ART-LICENCE.txt']):
            with open(os.path.join(leaks.REPO, path), encoding='utf-8') as fh:
                text = fh.read()
            self.assertIn('Remapster', text)
            self.assertIn('Akaden and Spalose', text)

    def test_what_the_licence_names_is_there(self):
        def read(path):
            with open(os.path.join(leaks.REPO, path), encoding='utf-8') as fh:
                return fh.read()
        art, notice = read(package.OURS['ART-LICENCE.txt']), read(package.OURS['NOTICE.txt'])
        themes = os.path.join(leaks.REPO, leaks.SOURCE, 'themes')
        self.assertEqual(sorted(leaks.THEMES), sorted(e.name for e in os.scandir(themes) if e.is_dir()))
        ships = sorted(n for n in os.listdir(os.path.join(themes, 'paper/paper/icons')) if n.startswith('ship-'))
        for name in [*leaks.THEMES, *ships]:
            self.assertIn(f'`{name}`', art)
        n = sum(m.get('source') == 'community' for path in glob.glob(os.path.join(leaks.REPO, 'zones/*/markers.json')) for m in json.loads(read(path))['markers'])
        boxes = len(json.loads(read('tools/gatherers/bounds.json')))
        for text in (art, notice, read('README.md')):
            self.assertIn(f'{n} positions', text)
            self.assertIn(f'{boxes:,} boxes', text)


def of_repository(path):
    return path.removeprefix('data/') if path.startswith('data/themes/') else path


class Package(unittest.TestCase):
    def setUp(self):
        self.data = {
            'data/themes/GUIDE.md': b'# Guide\n', 'data/markers.toml': b'a = 1\n', 'data/themes/paper/package.toml': b'b = 1\n', 'data/themes/paper/PICTURES.md': b'# All\n',
            'data/themes/paper/paper/theme.toml': b'c = 1\n', 'data/themes/paper/paper/compass/theme.toml': b'c = 1\n', 'data/themes/paper/paper/map.toml': b'd = 1\n', 'data/themes/paper/paper/map-dynamis.toml': b'd = 1\n', 'data/themes/paper/paper/icons/gear.svg': SVG, 'data/themes/paper/paper/icons/inn.png': png(),
            'data/themes/paper/paper/fonts/A[wght].ttf': b'\0\1\0\0font', 'data/themes/paper/paper/fonts/A-OFL.txt': b'OFL\n',
            'data/themes/midnight/package.toml': b'b = 1\n', 'data/themes/midnight/midnight/map-woe.toml': b'd = 1\n', 'data/themes/dark-clean/dark-clean/icons-dynamis/coin.svg': SVG,
            'data/themes/midnight/midnight/pictures/stars.jpg': jpg(), 'data/themes/game/package.toml': b'b = 1\n', 'data/themes/game/game-8/theme.toml': b'd = 1\n',
        }
        self.known = {of_repository(path): leaks.git_hash(b) for path, b in self.data.items()} | {'README.md': '0'}
        self.maps = {'1-2.svg.zst': packed(SVG), '1-2.json.zst': packed(b'{"a":1}'), 'index.json.zst': packed(b'{}'), 'SHA256SUMS': b'0  x\n'}
        self.sheets = {'paper-default.jpg': b'\xff\xd8\xffpaper', 'route-1-2.png': b'\x89PNG\r\n\x1a\nway'}
        self.way = b'<svg xmlns="http://www.w3.org/2000/svg"><path d="M0,0h9"/></svg>'
        self.maps |= {f'{name}.zst': packed(b) for name, b in self.sheets.items()}
        self.legal = {'LICENCES.txt': b'MIT\r\n', 'rust-standard-library.html': b'<p>MIT</p>'} | {name: b'ours\r\n' for name in package.OURS}
        self.install = {f'install/{name}.txt': b'Version VERSION\n' for name in ('windower', 'ashita')}

    def files(self, launcher='windower', library=None):
        lua = b"_addon.name = 'x'\n_addon.version = '1.2.3-beta.4' -- as the DLL\n"
        return package.contents(launcher, VERSION, library or dll(), self.maps, self.data, self.legal, self.install, lua)

    def check(self, files, change=None):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, 'x.zip')
            package.write_zip(path, files, (2026, 1, 2, 3, 4, 6))
            if change:
                change(path)
            return leaks.check(path, VERSION, self.known, FIND, self.sheets)

    def refused(self, why, files, change=None):
        with self.assertRaises(Stop) as e:
            self.check(files, change)
        self.assertIn(why, str(e.exception))

    def test_a_good_one_for_each_launcher(self):
        for launcher, library in [('windower', 'addons/remapster2/remapster2.dll'), ('ashita', 'plugins/remapster2.dll')]:
            files = self.files(launcher)
            self.assertIn(library, files)
            self.assertEqual(self.check(files), len(files))
        self.assertIn(f"_addon.version = '{VERSION}'\n".encode(), self.files()['addons/remapster2/remapster2.lua'])
        self.assertEqual(self.files()['remapster2-install.txt'], b'Version 1.2.3-beta.4, abcdef012\r\n')

    def test_the_same_bytes_each_time(self):
        with tempfile.TemporaryDirectory() as folder:
            both = []
            for name in 'ab':
                package.write_zip(os.path.join(folder, name), self.files(), (2026, 1, 2, 3, 4, 6))
                with open(os.path.join(folder, name), 'rb') as fh:
                    both.append(fh.read())
            self.assertEqual(*both)

    def test_whose_computer_it_was(self):
        said = 'says something about the computer'
        for text in ['made by JoSmith', 'at big-computer', '/data/work/checkout/x', '/home/somebody/x', r'C:\Users\x', '/wksp/9/x', 'x.pdb']:
            self.refused(said, self.files(library=dll(text.encode())))
            self.refused(said, self.files(library=dll(b'x' + text.encode('utf-16-le'))))
            self.refused(said, self.files() | {'addons/remapster2/maps/SHA256SUMS': text.encode()})
            self.refused(said, self.files() | {'addons/remapster2/maps/1-2.json.zst': packed(f'{{"a":"{text}"}}'.replace('\\', '/').encode())})
        # Only whole words count as names, and in the licences none, but folders do.
        self.check(self.files() | {'addons/remapster2/maps/SHA256SUMS': b'jojoba, banjo'})
        licence = 'addons/remapster2/licences/LICENCES.txt'
        self.check(self.files() | {licence: b'Copyright Jo Smith'})
        self.refused(said, self.files() | {licence: b'/home/jo/x'})
        self.assertEqual(leaks.private({'Akaden', 'Nobody Has This Name'}, 'HEAD'), {'Nobody Has This Name'})
        self.refused('names a file with debug information', self.files(library=dll(debug=2)))
        self.check(self.files(library=dll(debug=16)))

    def test_only_what_is_known(self):
        base = 'addons/remapster2/'
        for name in ['ref/art.png', 'data/themes/paper/paper/map.png', 'data/themes/moss/paper/icons/map.png', 'data/themes/moss/package.toml',
                     'themes/moss.zip', 'themes/paper/package.toml', 'data/themes/paper.zip', 'data/themes/moss-1.0.zip', 'data/themes/paper/paper/radar/theme.toml', 'maps/231.webp', 'settings/Jojoba.toml',
                     'remapster2.map', '../x.txt', 'data/themes/paper/paper/icons/Thumbs.db']:
            self.refused('is not known here', self.files() | {base + name: b'x'})
        self.refused('is a picture', self.files() | {base + 'maps/1-2.svg.zst': packed(b'\x89PNG\r\n\x1a\n')})
        for name, picture in [('default', b'\xff\xd8\xffmap'), ('other', self.sheets['paper-default.jpg'])]:
            self.refused('is not the paper', self.files() | {base + f'maps/paper-{name}.jpg.zst': packed(picture)})
        for name, picture in [('1-2', b'\x89PNG\r\n\x1a\nmap'), ('1-3', self.sheets['route-1-2.png'])]:
            self.refused('is not the route', self.files() | {base + f'maps/route-{name}.png.zst': packed(picture)})
        name = 'route-1-3.svg'
        self.refused('is not the route', self.files() | {base + f'maps/{name}.zst': packed(self.way)})
        self.sheets[name] = self.way
        self.check(self.files() | {base + f'maps/{name}.zst': packed(self.way)})
        for says, body in [('has a <image>', b'<image/>'), ('leads', b'<use href="a.svg"/>'), ('about the computer', b'<title>/home/me/a.svg</title>')]:
            self.sheets[name] = self.way.replace(b'<path', body + b'<path')
            self.refused(says, self.files() | {base + f'maps/{name}.zst': packed(self.sheets[name])})
        del self.sheets[name]
        self.refused('is not themes/GUIDE.md of the commit', self.files() | {base + 'data/themes/GUIDE.md': b'other'})
        for name in ['data/themes/paper/paper/icons/gear.svg', 'remapster2.lua', 'maps/1-2.svg.zst', *(f'licences/{n}' for n in package.OURS)]:
            files = self.files()
            del files[base + name]
            self.refused('is missing' if 'data' in name else 'nothing is like', files)

    def test_the_pictures_of_markers(self):
        name = 'data/themes/paper/paper/icons/inn.png'
        self.refused('is not themes', self.files() | {'addons/remapster2/' + name: png(25)})
        self.refused('is not themes', self.files() | {'addons/remapster2/data/themes/paper/paper/icons/map.png': png()})
        for why, data in [('is no PNG', b'x'), ('more in it than', png(more=b'by somebody')), ('more in it than', png(end=b'\0' * 12)),
                          ('unpack_from', png(end=b'x')), ('larger than 96', png(97)),
                          ('than its pixels', png(hidden=b'x')), ('than its pixels', png(behind=b'x'))]:
            self.known[of_repository(name)] = leaks.git_hash(data)
            self.refused(why, self.files() | {'addons/remapster2/' + name: data})

    def test_the_backgrounds_of_a_theme(self):
        name = 'data/themes/midnight/midnight/pictures/stars.jpg'
        self.refused('is not themes', self.files() | {'addons/remapster2/' + name: jpg(end=b'x')})
        for other in ['midnight/midnight/pictures/map.jpg', 'blueprint/blueprint/pictures/stars.jpg', 'midnight/paper/pictures/stars.jpg']:
            self.refused('is not known here', self.files() | {'addons/remapster2/data/themes/' + other: jpg()})
        for why, data in [('is no JPEG', b'x'), ('is no JPEG', jpg() + b'more'), ('more in it than', jpg(more=b'\xff\xfe\0\x07by me')),
                          ('more in it than', jpg(more=b'\xff\xe1\0\x08Exif\0\0')), ('more in it than', jpg(end=b'\xff\xd9x'))]:
            self.known[of_repository(name)] = leaks.git_hash(data)
            self.refused(why, self.files() | {'addons/remapster2/' + name: data})
        # Ours are made of numbers alone, and pass.
        for name, data in sky.make().items():
            with open(os.path.join(leaks.REPO, sky.FOLDER, name), 'rb') as fh:
                self.assertEqual(fh.read(), data, name)
            leaks.check_jpg(data)

    def test_no_picture_inside_a_map(self):
        for inside, why in [('<image href="#a"/>', '<image>'), ('<use href="other.svg#a"/>', 'leads somewhere else'),
                            ('<rect fill="url(data:image/png;base64,AA)"/>', 'leads somewhere else'),
                            ('<style>path{fill:url(DATA:image/png;base64,AA)}</style>', 'leads somewhere else'),
                            ("<style>@import 'x.css';</style>", 'leads somewhere else'), ('<title>' + 'iVBORw0KGgo' * 12 + '</title>', 'holds something'),
                            ('<style>path{fill:url(x.svg#a)}</style>', 'leads somewhere else'), ('<metadata>x</metadata>', '<metadata>'),
                            ('<!-- by somebody -->', 'comment')]:
            svg = SVG.replace(b'</svg>', inside.encode() + b'</svg>')
            self.refused(why, self.files() | {'addons/remapster2/maps/1-2.svg.zst': packed(svg)})

        maps = 'addons/remapster2/maps/'
        self.refused('holds something', self.files() | {maps + '1-2.json.zst': packed(b'{"a":"data:image/png;base64,AA"}')})
        for lines in (['QUJD' * 19] * 5, '\n'.join(['QUJD' * 19] * 5)):
            self.refused('holds something', self.files() | {maps + '1-2.json.zst': packed(json.dumps({'a': lines}).encode())})
        for more in (b'more', packed(b'{}')):
            self.refused('nothing else', self.files() | {maps + '1-2.json.zst': packed(b'{}') + more})

    def test_the_right_library(self):
        self.refused('hooks for tests', self.files(library=dll(b'standin_panic')))
        self.refused('is not version', self.files(library=dll().replace(VERSION.encode(), b'1.2.3+000000000')))
        self.refused('is no DLL', self.files(library=b'x'))

    def test_no_more_about_a_file_than_its_name_and_time(self):
        def owner(path):
            with zipfile.ZipFile(path, 'a') as z:
                z.comment = b'x'
        self.refused('a comment', self.files(), owner)

        def attributes(path):
            with zipfile.ZipFile(path, 'a') as z:
                info = zipfile.ZipInfo('addons/remapster2/maps/3-4.json.zst')
                info.external_attr = 0o755 << 16
                z.writestr(info, packed(b'{}'))
        self.refused('more about itself', self.files(), attributes)


if __name__ == '__main__':
    unittest.main()
