"""What `mg install` downloads (downloads.py): pins, checks, conda's prefix, the fonts, and Recast's compiler."""
import contextlib
import io
import json
import os
import pathlib
import re
import shutil
import tarfile
import tempfile
import unittest
import zipfile
from unittest import mock

from tools.mapgen import bake, downloads as D

PH = '/home/conda/feedstock_root/build_artifacts/x_' + 'placehold_' * 20      # conda's placeholder, 230 characters


class Folder(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.dir = d.name

    def path(self, name):
        return os.path.join(self.dir, name)

    def file(self, name, data=b''):
        path = os.path.join(self.dir, *name.split('/'))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'wb') as fh:
            fh.write(data)
        return path


class Pins(unittest.TestCase):
    def test_the_lock_names_every_package_by_its_checksum(self):
        doc = D._lock()
        self.assertEqual(doc['librsvg'], D.RSVG)
        self.assertEqual(sorted(doc['platforms']), sorted(D.PLATFORMS))
        for plat, packages in doc['platforms'].items():
            names = {p['name'] for p in packages}
            self.assertIn('librsvg', names, plat)
            self.assertIn('fontconfig', names, plat)
            self.assertEqual([p['version'] for p in packages if p['name'] == 'librsvg'], [D.RSVG])
            for p in packages:
                self.assertRegex(p['sha256'], r'^[0-9a-f]{64}$')
                self.assertTrue(p['url'].startswith(f'https://conda.anaconda.org/conda-forge/{plat}/')
                                or p['url'].startswith('https://conda.anaconda.org/conda-forge/noarch/'), p['url'])
                self.assertTrue(p['url'].endswith('.conda'), p['url'])
                self.assertFalse([s for s in D.SKIP if re.fullmatch(s.replace('*', '.*'), p['name'])], p['name'])
            self.assertFalse(names & {'python', 'openssl'}, plat)

    def test_the_fonts_are_pinned(self):
        self.assertRegex(D.FONTS_COMMIT, r'^[0-9a-f]{40}$')
        for name, (family, win_name, path, digest) in D.FONTS.items():
            self.assertRegex(digest, r'^[0-9a-f]{64}$')
            self.assertEqual(os.path.basename(path), name)
            self.assertTrue(win_name.startswith(family) and win_name.endswith('(TrueType)'))

    def test_each_tool_is_pinned_by_hash(self):
        for name, version in D.TOOLS.items():
            with self.subTest(name), open(os.path.join(D.PINS, f'{name}.txt'), encoding='utf-8') as fh:
                lines = [ln.strip() for ln in fh if not ln.startswith('#')]
            self.assertEqual(lines[0], f'{name}=={version} \\')
            self.assertTrue(lines[1:])
            for ln in lines[1:]:
                self.assertRegex(ln, r'^--hash=sha256:[0-9a-f]{64}( \\)?$')
            self.assertFalse(lines[-1].endswith('\\'))


class Tool(Folder):
    """A PyPI tool goes into its own folder once, with uv checking every file against pins/<name>.txt."""

    def install(self, fail=False, **kw):
        def run(cmd, check):
            if fail:
                raise D.subprocess.CalledProcessError(1, cmd)
            target = cmd[cmd.index('--target') + 1]
            os.makedirs(os.path.join(target, 'ziglang'))
            return mock.Mock(returncode=0)
        with mock.patch.object(D, 'CODE', self.dir), mock.patch.dict(os.environ, {'UV': '/opt/uv'}), \
                mock.patch.object(D.subprocess, 'run', side_effect=run) as ran:
            return D.tool('ziglang', **kw), ran

    def test_installed_once_and_checked(self):
        got, ran = self.install()
        cmd = ran.call_args[0][0]
        self.assertEqual(cmd[:4], ['/opt/uv', 'pip', 'install', '--quiet'])
        self.assertIn('--require-hashes', cmd)
        self.assertIn('--no-deps', cmd)
        self.assertEqual(cmd[cmd.index('-r') + 1], os.path.join(D.PINS, 'ziglang.txt'))
        self.assertEqual(os.path.basename(got), f'ziglang-{D.TOOLS["ziglang"]}-py{D.sys.version_info[0]}{D.sys.version_info[1]}')
        self.assertTrue(os.path.isfile(os.path.join(got, D.MARK)))
        self.assertFalse(os.path.exists(got + '.new'))
        self.assertEqual(self.install()[1].call_count, 0)           # there already
        self.assertEqual(self.install(force=True)[1].call_count, 1)

    def test_one_stopped_in_the_middle_of_the_swap_needs_no_download(self):
        """The old folder was set aside and the new one not yet in its place."""
        got, _ = self.install()
        with mock.patch.object(D, 'RSVG_DIR', self.path('rsvg')), mock.patch.object(D, 'CACHE', self.dir), \
                mock.patch.object(D, 'conda_platform', return_value='linux-64'), mock.patch.object(D.osys, 'WINDOWS', False), \
                mock.patch.object(D, 'get', side_effect=D.Failed('a download')):
            exe = self.file('rsvg/bin/rsvg-convert')
            self.file(f'rsvg/{D.MARK}', D._stamp(D._lock()['platforms']['linux-64']).encode())
            for folder, install in ((got, lambda: self.install()[1].call_count), (self.path('rsvg'), D.install_rsvg)):
                os.rename(folder, folder + '.old')
                self.assertIn(install(), (0, exe))
                self.assertTrue(os.path.isfile(os.path.join(folder, D.MARK)))
                self.assertFalse(os.path.exists(folder + '.old'))

    def test_a_failure_leaves_nothing_half_there(self):
        with self.assertRaisesRegex(D.Failed, 'pins/ziglang.txt'):
            self.install(fail=True)
        self.assertFalse(os.path.exists(os.path.join(self.dir, D.THIRD_PARTY, 'pypi', f'ziglang-{D.TOOLS["ziglang"]}')))

    def test_zig_is_in_the_package(self):
        with mock.patch.object(D, 'tool', return_value='/t/zig-pkg') as tool, mock.patch.object(D.osys, 'WINDOWS', False):
            self.assertEqual(D.zig_cxx(), [os.path.join('/t/zig-pkg', 'ziglang', 'zig'), 'c++'])
        tool.assert_called_once_with('ziglang', False)
        with mock.patch.object(D, 'tool', return_value='/t/zig-pkg'), mock.patch.object(D.osys, 'WINDOWS', True):
            self.assertTrue(D.zig_cxx()[0].endswith('zig.exe'))

    def test_no_uv(self):
        with mock.patch.dict(os.environ, {'UV': ''}), mock.patch.object(D.shutil, 'which', return_value=None), \
                self.assertRaisesRegex(D.Failed, 'no uv'):
            D.uv()


class Get(Folder):
    def test_a_good_download_stays_a_bad_one_never_replaces_it(self):
        src = self.file('src/a.bin', b'remapster')
        url, good = pathlib.Path(src).as_uri(), D.sha256(src)
        out = os.path.join(self.dir, 'cache', 'a.bin')
        self.assertEqual(D.get(url, good, out), out)
        os.remove(src)
        self.assertEqual(D.get(url, good, out), out)                # downloaded once
        self.file('src/a.bin', b'changed')
        with self.assertRaisesRegex(D.Failed, 'removed: run it again'):
            D.get(url, '0' * 64, out)
        self.assertEqual(os.listdir(os.path.dirname(out)), ['a.bin'])     # the new one went
        self.assertEqual(D.sha256(out), good)                              # the one there stayed

    def test_a_wrong_file_is_downloaded_again(self):
        src = self.file('src/a.bin', b'remapster')
        out = self.file('cache/a.bin', b'half')
        self.assertEqual(D.get(pathlib.Path(src).as_uri(), D.sha256(src), out), out)
        with open(out, 'rb') as fh:
            self.assertEqual(fh.read(), b'remapster')

    def test_force_downloads_again(self):
        src = self.file('src/a.bin', b'remapster')
        url, good = pathlib.Path(src).as_uri(), D.sha256(src)
        out = D.get(url, good, os.path.join(self.dir, 'cache', 'a.bin'))
        os.remove(src)
        with self.assertRaises(D.Failed):
            D.get(url, good, out, force=True)
        self.assertEqual(D.sha256(out), good)                              # offline, the good one stays
        self.assertEqual(os.listdir(os.path.dirname(out)), ['a.bin'])

    def test_offline_it_names_the_address_and_says_to_try_again(self):
        url = pathlib.Path(self.dir, 'not-there.bin').as_uri()
        with self.assertRaises(D.Failed) as e:
            D.get(url, '0' * 64, os.path.join(self.dir, 'cache', 'x.bin'))
        self.assertIn(f'cannot download {url}', str(e.exception))
        self.assertIn('Check the connection, then run it again', str(e.exception))
        self.assertEqual(os.listdir(os.path.join(self.dir, 'cache')), [])       # no .part left

    def test_a_silent_server_times_out(self):
        import urllib.request
        with mock.patch.object(urllib.request, 'urlopen', side_effect=TimeoutError('timed out')) as op, \
                self.assertRaisesRegex(D.Failed, 'timed out'):
            D.get('https://example.org/a', '0' * 64, os.path.join(self.dir, 'a'))
        self.assertEqual(op.call_args.kwargs['timeout'], D.TIMEOUT)

    def answer(self, response, url='https://example.org/a.bin'):
        """get() with urlopen answering `response`, or raising it."""
        import urllib.request
        kw = {'side_effect': response} if isinstance(response, BaseException) else {'return_value': response}
        with mock.patch.object(urllib.request, 'urlopen', **kw), self.assertRaises(D.Failed) as e:
            D.get(url, '0' * 64, os.path.join(self.dir, 'cache', 'a.bin'))
        self.assertEqual(os.listdir(os.path.join(self.dir, 'cache')), [])       # no .part, no .new
        return str(e.exception)

    def test_an_answer_that_is_not_http(self):
        import http.client
        said = self.answer(http.client.BadStatusLine('SSH-2.0-OpenSSH'))
        self.assertIn('cannot download https://example.org/a.bin: ', said)
        self.assertIn('run it again', said)

    def test_a_chunked_answer_that_breaks_off(self):
        import http.client

        class Broken(Answer):
            def read(self, n=-1):
                raise http.client.IncompleteRead(b'rem', 6)
        said = self.answer(Broken(b'', {}))
        self.assertIn('the download of https://example.org/a.bin was cut short. Check the connection', said)

    def test_an_answer_shorter_than_it_said(self):
        said = self.answer(Answer(b'remapster', {'Content-Length': '100'}))
        self.assertIn('was cut short, at 9 of 100 bytes', said)
        self.assertNotIn('SHA-256', said)


class SwapFolder(Folder):
    def swap(self):
        """A new librsvg in place of the old one: what the folder holds then, and what is beside it."""
        self.file('rsvg.new/bin/exe', b'new')
        try:
            D._swap_folder(os.path.join(self.dir, 'rsvg.new'), os.path.join(self.dir, 'rsvg'))
        finally:
            with open(os.path.join(self.dir, 'rsvg', 'bin', 'exe'), 'rb') as fh:
                self.now = fh.read(), sorted(os.listdir(self.dir))

    def test_the_new_folder_or_the_old_one_whole(self):
        self.swap()                                                # there was none
        self.file('rsvg/bin/exe', b'old')
        self.file('rsvg.old/x')                                    # of an install that was stopped
        self.swap()
        self.assertEqual(self.now, (b'new', ['rsvg']))
        self.file('rsvg/bin/exe', b'old')
        real = D.osys.rename
        for fails in ('rsvg', 'rsvg.new'):
            def rename(src, dst):
                if os.path.basename(src) == fails:
                    raise PermissionError(13, 'Access is denied')
                real(src, dst)
            with self.subTest(fails=fails), mock.patch.object(D.osys, 'rename', rename):
                with self.assertRaisesRegex(D.Failed, 'cannot replace .*rsvg: Access is denied'):
                    self.swap()
                self.assertEqual(self.now, (b'old', ['rsvg']))

    @unittest.skipUnless(D.osys.WINDOWS, 'elsewhere an open file is in nobody\'s way')
    def test_while_a_program_in_it_runs(self):
        self.file('rsvg/bin/exe', b'old')
        with open(os.path.join(self.dir, 'rsvg', 'bin', 'exe'), 'rb'), self.assertRaises(D.Failed):
            self.swap()
        self.assertEqual(self.now, (b'old', ['rsvg']))
        self.swap()
        self.assertEqual(self.now, (b'new', ['rsvg']))


class Answer(io.BytesIO):
    """What urlopen answers: a body and its headers."""

    def __init__(self, data, headers):
        super().__init__(data)
        self.headers = headers


class Prefix(Folder):
    def test_text_gets_the_prefix(self):
        path = self.file('fonts.conf', f'<dir>{PH}/fonts</dir><cachedir>{PH}/var</cachedir>'.encode())
        D.relocate(path, PH, '/home/me/build/third_party/librsvg', 'text')
        with open(path) as fh:
            self.assertEqual(fh.read(), '<dir>/home/me/build/third_party/librsvg/fonts</dir>'
                                        '<cachedir>/home/me/build/third_party/librsvg/var</cachedir>')

    def test_a_binary_keeps_its_length(self):
        data = b'\x7fELF\0' + f'{PH}/etc/fonts'.encode() + b'\0\0more\0' + f'{PH}/share:{PH}/lib'.encode() + b'\0end'
        path = self.file('libfontconfig.so', data)
        D.relocate(path, PH, '/opt/rsvg', 'binary')
        with open(path, 'rb') as fh:
            got = fh.read()
        self.assertEqual(len(got), len(data))
        strings = got.split(b'\0')
        self.assertIn(b'/opt/rsvg/etc/fonts', strings)
        self.assertIn(b'/opt/rsvg/share:/opt/rsvg/lib', strings)
        self.assertTrue(got.endswith(b'\0end') and got.startswith(b'\x7fELF\0'))
        self.assertNotIn(b'placehold', got)

    def test_a_prefix_longer_than_the_placeholder_is_refused(self):
        path = self.file('lib.so', f'{PH}/x\0'.encode())
        with self.assertRaisesRegex(D.Failed, 'shorter path'):
            D.relocate(path, PH, '/' + 'x' * 300, 'binary')

    def test_only_rsvg_convert_of_the_programs(self):
        for name, wanted in (('bin/rsvg-convert', True), ('bin/xz', False), ('bin/fc-cache', False),
                             ('lib/libcairo.so.2', True), ('include/cairo.h', False), ('etc/fonts/fonts.conf', True),
                             ('Library/bin/rsvg-convert.exe', True), ('Library/bin/cairo.dll', True),
                             ('Library/bin/xz.exe', False), ('Library/include/cairo.h', False), ('Scripts/x.py', False)):
            self.assertEqual(D._wanted(name), wanted, name)


def tar(members):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w') as t:
        for name, data in members.items():
            info = tarfile.TarInfo(name)
            info.size, info.mode = len(data), 0o755
            t.addfile(info, io.BytesIO(data))
    return buf.getvalue()


class Unpack(Folder):
    def conda(self, stem, files, paths):
        """A .conda package whose tar files are stored as they are; `_unzstd` is mocked to copy them."""
        path = os.path.join(self.dir, f'{stem}.conda')
        with zipfile.ZipFile(path, 'w') as z:
            z.writestr('metadata.json', '{"conda_pkg_format_version": 2}')
            z.writestr(f'pkg-{stem}.tar.zst', tar(files))
            z.writestr(f'info-{stem}.tar.zst', tar({'info/paths.json': json.dumps({'paths': paths}).encode()}))
        return path

    def test_a_package_unpacked_and_moved(self):
        conda = self.conda('fontconfig-2.18.4-h0', {'etc/fonts/fonts.conf': f'<dir>{PH}/fonts</dir>'.encode(),
                                                     'lib/libfontconfig.so.1': f'x{PH}/etc\0y'.encode(),
                                                     'bin/fc-cache': b'#!', 'include/fontconfig.h': b''},
                           [{'_path': 'etc/fonts/fonts.conf', 'prefix_placeholder': PH, 'file_mode': 'text'},
                            {'_path': 'lib/libfontconfig.so.1', 'prefix_placeholder': PH, 'file_mode': 'binary'},
                            {'_path': 'bin/fc-cache', 'prefix_placeholder': PH, 'file_mode': 'text'}])
        into, work = os.path.join(self.dir, 'new'), os.path.join(self.dir, 'work')
        os.makedirs(work)
        with mock.patch.object(D, '_unzstd', lambda pairs: [shutil.copy(a, b) for a, b in pairs]):
            D.unpack(conda, into, '/opt/rsvg', work)
        got = {os.path.relpath(os.path.join(d, n), into).replace(os.sep, '/') for d, _, ns in os.walk(into) for n in ns}
        self.assertEqual(got, {'etc/fonts/fonts.conf', 'lib/libfontconfig.so.1'})
        with open(os.path.join(into, 'etc', 'fonts', 'fonts.conf')) as fh:
            self.assertEqual(fh.read(), '<dir>/opt/rsvg/fonts</dir>')
        with open(os.path.join(into, 'lib', 'libfontconfig.so.1'), 'rb') as fh:
            self.assertEqual(fh.read().split(b'\0')[0], b'x/opt/rsvg/etc')
        self.assertEqual(os.listdir(work), [])                     # the tar files go


class Use(Folder):
    def test_the_download_goes_first_on_path_once(self):
        exe = self.file('librsvg/bin/rsvg-convert')
        self.file(f'librsvg/{D.MARK}', b'x\n')
        with mock.patch.object(D, 'RSVG_DIR', os.path.join(self.dir, 'librsvg')), \
                mock.patch.dict(os.environ, {'PATH': '/usr/bin'}), mock.patch.object(D.osys, 'WINDOWS', False):
            self.assertEqual(D.use(), exe)
            D.use()
            self.assertEqual(os.environ['PATH'], os.path.dirname(exe) + os.pathsep + '/usr/bin')
            self.assertFalse(D.rsvg_current())                     # another stamp than the lock's

    def test_without_it_nothing_changes(self):
        with mock.patch.object(D, 'RSVG_DIR', os.path.join(self.dir, 'none')), mock.patch.dict(os.environ, {'PATH': '/usr/bin'}):
            self.assertIsNone(D.use())
            self.assertEqual(os.environ['PATH'], '/usr/bin')

    def test_a_half_unpacked_one_does_not_count(self):
        self.file('librsvg/bin/rsvg-convert')
        with mock.patch.object(D, 'RSVG_DIR', os.path.join(self.dir, 'librsvg')), mock.patch.object(D.osys, 'WINDOWS', False):
            self.assertIsNone(D.rsvg_convert())

    def test_windows_lays_out_text_with_fontconfig(self):
        with mock.patch.object(D, 'RSVG_DIR', os.path.join(self.dir, 'none')), mock.patch.object(D.osys, 'WINDOWS', True), \
                mock.patch.dict(os.environ, {'PATH': 'C:/x'}):
            os.environ.pop('PANGOCAIRO_BACKEND', None)
            D.use()
            self.assertEqual(os.environ['PANGOCAIRO_BACKEND'], 'fc')
            os.environ['PANGOCAIRO_BACKEND'] = 'win32'             # one set by hand stays
            D.use()
            self.assertEqual(os.environ['PANGOCAIRO_BACKEND'], 'win32')
        with mock.patch.object(D, 'RSVG_DIR', os.path.join(self.dir, 'none')), mock.patch.object(D.osys, 'WINDOWS', False), \
                mock.patch.dict(os.environ, {}):
            os.environ.pop('PANGOCAIRO_BACKEND', None)
            D.use()
            self.assertNotIn('PANGOCAIRO_BACKEND', os.environ)

    def test_no_librsvg_for_another_system(self):
        with mock.patch.object(D.platform, 'machine', return_value='arm64'), self.assertRaisesRegex(D.Failed, 'INSTALL'):
            D.install_rsvg()


class Fonts(Folder):
    def test_where_a_user_s_fonts_go(self):
        with mock.patch.dict(os.environ, {'XDG_DATA_HOME': '/x/share'}), mock.patch.object(D.osys, 'MACOS', False), \
                mock.patch.object(D.osys, 'WINDOWS', False):
            self.assertEqual(D.fonts_dir(), os.path.join('/x/share', 'fonts', 'remapster'))

    def test_which_are_missing_by_fc_list(self):
        said = 'Crimson Pro,Crimson Pro SemiBold\nNoto Serif\n'
        with mock.patch.object(D.osys, 'WINDOWS', False), mock.patch.object(D.shutil, 'which', return_value='/bin/fc-list'), \
                mock.patch.object(D.subprocess, 'run', return_value=mock.Mock(stdout=said)):
            self.assertEqual(D.fonts_missing(), ['Uncial Antiqua'])

    def install(self, get=None, force=False):
        """install_fonts into fonts/, `get` standing in for the download (by default: the right file, into the cache)."""
        def good(url, digest, path, force):
            self.assertIn(D.FONTS_COMMIT, url)
            self.assertNotIn('[', url)                              # quoted
            self.assertEqual(os.path.dirname(path), os.path.join(self.dir, 'cache', 'fonts'))
            self.file(os.path.relpath(path, self.dir), digest.encode())
            return path
        with mock.patch.object(D, 'fonts_dir', return_value=os.path.join(self.dir, 'fonts')), \
                mock.patch.object(D, 'CACHE', os.path.join(self.dir, 'cache')), \
                mock.patch.object(D, 'FONTS_HERE', os.path.join(self.dir, 'addon')), \
                mock.patch.object(D, 'sha256', side_effect=lambda p: pathlib.Path(p).read_text()), \
                mock.patch.object(D, 'get', side_effect=get or good) as got, mock.patch.object(D.osys, 'WINDOWS', False), \
                mock.patch.object(D.osys, 'MACOS', False), mock.patch.object(D.shutil, 'which', return_value=None):
            return D.install_fonts(force=force), got

    def test_installed_into_the_user_s_folder(self):
        self.assertEqual(self.install()[0], os.path.join(self.dir, 'fonts'))
        self.assertEqual(sorted(os.listdir(os.path.join(self.dir, 'fonts'))), sorted(D.FONTS))
        for name, (_, _, _, digest) in D.FONTS.items():
            with open(os.path.join(self.dir, 'fonts', name)) as fh:
                self.assertEqual(fh.read(), digest)
        self.assertFalse(self.install()[1].call_args.args[3])
        self.assertTrue(self.install(force=True)[1].call_args.args[3])

    def test_the_addon_s_fonts_need_no_download(self):
        first, *rest = D.FONTS
        for name in D.FONTS:
            self.assertEqual(D.sha256(os.path.join(D.FONTS_HERE, name)), D.FONTS[name][3])
            self.file(f'addon/{name}', (D.FONTS[name][3] if name != first else 'another version').encode())
        got = self.install()[1]
        self.assertEqual([c.args[1] for c in got.call_args_list], [D.FONTS[first][3]])      # only the one that is another

    def test_a_user_s_file_stays_until_the_download_is_good(self):
        name = next(iter(D.FONTS))
        mine = self.file(f'fonts/{name}', b'my own')
        with self.assertRaisesRegex(D.Failed, 'offline'):
            self.install(get=mock.Mock(side_effect=D.Failed('offline')))
        with open(mine, 'rb') as fh:
            self.assertEqual(fh.read(), b'my own')
        self.install()
        with open(mine) as fh:
            self.assertEqual(fh.read(), D.FONTS[name][3])

    def test_a_font_another_program_holds(self):
        """On Windows a font another program has open cannot be replaced: it stays as it was, and no .new is left."""
        name = next(iter(D.FONTS))
        mine = self.file(f'fonts/{name}', b'my own')
        with mock.patch.object(D.osys, 'replace', side_effect=PermissionError(13, 'Access is denied')), \
                self.assertRaisesRegex(D.Failed, r'cannot be replaced \(Access is denied\).*run it again'):
            self.install(force=True)
        with open(mine, 'rb') as fh:
            self.assertEqual(fh.read(), b'my own')
        self.assertEqual(os.listdir(os.path.join(self.dir, 'fonts')), [name])

    def test_force_leaves_a_font_that_is_right(self):
        self.install()
        with mock.patch.object(D.osys, 'replace', side_effect=PermissionError(13, 'Access is denied')):
            self.install(force=True)                                     # nothing to replace: nothing held


class Command(unittest.TestCase):
    def test_a_part_it_does_not_know(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            D.main(['everything'])

    def test_each_part_says_what_it_did_and_a_failure_is_reported(self):
        with mock.patch.object(D, 'install_fonts', return_value='/f'), \
                mock.patch.object(D, 'install_rsvg', side_effect=D.Failed('no network')), \
                contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(D.main(['fonts', 'rsvg']), 1)
        self.assertIn('fonts: Crimson Pro, Uncial Antiqua in /f', out.getvalue())
        self.assertIn('rsvg: no network', err.getvalue())

    def test_force_does_each_part_again(self):
        with mock.patch.object(D, 'install_fonts', return_value='/f') as fonts, \
                mock.patch.object(D, 'install_rsvg', return_value='/r') as rsvg, \
                mock.patch.object(bake, 'build_recast', return_value='/b') as recast, \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(D.main(['--force']), 0)
        fonts.assert_called_once_with(force=True)
        rsvg.assert_called_once_with(force=True)
        recast.assert_called_once_with(force=True, fetch=True)


class RecastCompiler(Folder):
    """build-recast compiles with $CXX where it is set, else with the pinned zig c++, for any x86-64."""

    def build(self, env):
        src = os.path.join(self.dir, 'recastnavigation', 'Recast')
        self.file('recastnavigation/Recast/Source/Recast.cpp')
        os.makedirs(os.path.join(src, 'Include'), exist_ok=True)
        with mock.patch.object(bake, 'RECAST_DIR', os.path.join(self.dir, 'recastnavigation')), \
                mock.patch.object(bake, 'BAKE_BIN', os.path.join(self.dir, 'bin', 'bake')), \
                mock.patch.dict(os.environ, env), mock.patch.object(bake.subprocess, 'run') as run:
            bake.build_recast(force=True)
        return run.call_args[0][0]

    def test_zig_without_cxx(self):
        with mock.patch.object(bake, 'zig_cxx', return_value=['/t/zig', 'c++']):
            os.environ.pop('CXX', None)
            cmd = self.build({})
        self.assertEqual(cmd[:3], ['/t/zig', 'c++', '-mcpu=baseline'])
        self.assertIn('-ffp-contract=off', cmd)

    def recast(self, files):
        """A Recast release with these files under its Recast/ folder, as get() leaves it."""
        return self.file('recast.tar.gz', tar({f'recastnavigation-1.6.0/Recast/{k}': v for k, v in files.items()}))

    def test_fetch_replaces_the_sources_once_the_new_ones_are_there(self):
        self.file('recastnavigation/Recast/Source/Old.cpp')
        self.file('recastnavigation/Recast/Include/Old.h')
        tgz = self.recast({'Source/Recast.cpp': b'new', 'Include/Recast.h': b''})
        with mock.patch.object(bake, 'RECAST_DIR', os.path.join(self.dir, 'recastnavigation')), \
                mock.patch.object(bake, 'BAKE_BIN', os.path.join(self.dir, 'bin', 'bake')), \
                mock.patch.object(bake, 'get', return_value=tgz) as get, \
                mock.patch.object(bake, 'zig_cxx', return_value=['/t/zig', 'c++']), mock.patch.object(bake.subprocess, 'run'):
            bake.build_recast(force=True, fetch=True)
        self.assertTrue(get.call_args.args[3])
        self.assertEqual(sorted(os.listdir(os.path.join(self.dir, 'recastnavigation', 'Recast', 'Source'))), ['Recast.cpp'])
        self.assertFalse(os.path.exists(os.path.join(self.dir, 'recastnavigation.new')))

    def test_force_offline_leaves_a_working_install(self):
        """`mg install --force` without a connection fails, and every bake after it still builds nothing and works."""
        self.file('recastnavigation/Recast/Source/Recast.cpp', b'old')
        os.makedirs(os.path.join(self.dir, 'recastnavigation', 'Recast', 'Include'))
        bake_bin = self.file('bin/bake', b'built')
        offline = D.Failed('cannot download https://github.com/...v1.6.0.tar.gz')
        with mock.patch.object(bake, 'RECAST_DIR', os.path.join(self.dir, 'recastnavigation')), \
                mock.patch.object(bake, 'BAKE_BIN', bake_bin), mock.patch.object(bake, 'get', side_effect=offline) as get, \
                mock.patch.object(bake, 'zig_cxx', side_effect=offline), mock.patch.object(bake.subprocess, 'run') as run:
            with self.assertRaises(D.Failed):
                bake.build_recast(force=True, fetch=True)
            self.assertEqual(bake.build_recast(), bake_bin)                    # as every bake calls it
        self.assertEqual(get.call_count, 1)
        run.assert_not_called()
        with open(os.path.join(self.dir, 'recastnavigation', 'Recast', 'Source', 'Recast.cpp'), 'rb') as fh:
            self.assertEqual(fh.read(), b'old')

    def test_cxx_wins(self):
        cmd = self.build({'CXX': '/usr/bin/g++'})
        self.assertEqual(cmd[0], '/usr/bin/g++')
        self.assertNotIn('ziglang', ' '.join(cmd))
        self.assertIn('-ffp-contract=off', cmd)


if __name__ == '__main__':
    unittest.main()
