"""Sending maps from the editor (editsend.py): what is in the commit and whose name is on it, what is refused, and that the checkout stays as it is.
GitHub is a bare repository in a folder here: git takes that for its address, and nobody is asked for an account."""
import io
import json
import os
import subprocess
import tempfile
import time
import unittest
import urllib.error
import urllib.parse
from unittest import mock

from tools.mapgen import edit, editmarkers as M, editsend as S, editwork as W, osys
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests.test_edit import Served
from tools.mapgen.tests.test_editdoc import MAP, Repo
from tools.mapgen.tests.test_editmarkers import Case, TOWN

ME = {'login': 'Spalose', 'id': 7}
UP = '230/1'
MAPS = [{'map': MAP, 'name': "Southern San d'Oria", 'line': None}, {'map': UP, 'name': 'The cellar', 'line': 'Map #2'}]


class GitHub:
    """For a test case with a `repo`: the bare repository, and a second checkout of it for what others do."""

    def begin(self, maps):
        self.maps = maps
        self.hub, self.other = tempfile.mkdtemp(), tempfile.mkdtemp()
        for d in (self.hub, self.other):
            self.addCleanup(osys.rmtree, d)
        for d in (self.repo, self.hub):
            self.git('init', '-q', '-b', 'master', *(['--bare'] if d == self.hub else []), at=d)
        for k, v in (('user.name', 'Real Name'), ('user.email', 'real@example.com'), ('core.autocrlf', 'false'), ('remote.origin.url', 'https://x:secret@github.com/Remapster/Remapster.git'),
                     ('remote.origin.fetch', '+refs/heads/*:refs/remotes/origin/*'), (f'url.{self.hub.replace(os.sep, "/")}.insteadOf', 'https://x:secret@github.com/Remapster/Remapster.git')):
            self.git('config', k, v)
        with open(os.path.join(self.repo, '.git/info/exclude'), 'a') as fh:
            fh.write('build/\n')
        self.commit()
        self.git('push', '-qu', 'origin', 'master')
        self.git('clone', '-q', '-c', 'core.autocrlf=false', self.hub, '.', at=self.other)

    def git(self, *args, at=None):
        p = subprocess.run(['git', '-C', at or self.repo, '-c', 'user.name=t', '-c', 'user.email=t@example.com', *args], capture_output=True, encoding='utf-8')
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout.strip()

    def commit(self, at=None):
        self.git('add', 'zones', at=at)
        self.git('commit', '-qm', 'x', at=at)

    def on_master(self, name, text):
        """Somebody else's change is merged."""
        with open(os.path.join(self.other, 'zones', name), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
        self.commit(self.other)
        self.git('push', '-q', 'origin', 'master', at=self.other)

    def merge(self, branch):
        self.git('pull', '-q', '--no-rebase', 'origin', branch, at=self.other)
        self.git('push', '-q', 'origin', 'HEAD:master', at=self.other)

    def branches(self):
        return self.git('for-each-ref', '--format=%(refname:short)', 'refs/heads', at=self.hub).split()

    def paths(self, branch):
        return self.git('diff', '--name-only', f'{branch}^', branch, at=self.hub).split('\n')

    def there(self, branch, path):
        return self.git('show', f'{branch}:zones/{path}', at=self.hub)

    def rows(self):
        return {r['map']: r for r in S.sendable(self.repo, self.maps, edit.changed(self.repo))}

    def send(self, *keys, who=ME, busy=set):
        return S.send(self.repo, self.maps, lambda: edit.changed(self.repo), list(keys), who, busy)

    def refused(self, words, *keys, **how):
        """Not sent, with these words, and GitHub is as before."""
        was = self.git('for-each-ref', at=self.hub)
        with self.assertRaises(S.Cannot) as e:
            self.send(*keys, **how)
        self.assertIn(words, str(e.exception))
        self.assertNotIn('secret', str(e.exception))
        self.assertEqual(self.git('for-each-ref', at=self.hub), was)
        return str(e.exception)

    def checkout(self):
        """All that must stay as it is."""
        with open(os.path.join(self.repo, '.git/index'), 'rb') as fh:
            index = fh.read()
        return index, *(self.git(*a) for a in (['status', '--porcelain', '-uall'], ['diff', 'HEAD'], ['rev-parse', 'HEAD', '--symbolic-full-name', 'HEAD'], ['config', '--local', '--list'],
                                               ['for-each-ref', 'refs/heads', 'refs/stash']))


class Sending(GitHub, Repo):
    def setUp(self):
        super().setUp()
        self.up = Bundle(UP, self.repo)
        os.makedirs(self.up.zone)
        for name in ('labels.json', 'map.svg'):
            self.write(name, self.file(name), self.up)
        self.begin(MAPS)

    def write(self, name, text, b=None):
        path = os.path.join((b or self.b).zone, *name.split('/'))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)

    def save(self, n, b=None):
        b, was = b or self.b, W.before(b or self.b)
        self.write('labels.json', f'{{"labels": [], "n": {n}}}\n', b)
        W.saved(b, 'Spalose', was)

    def edit(self, n, b=None):
        """Save and compose."""
        self.save(n, b)
        since = time.time_ns()
        self.write('map.svg', f'<svg n="{n}"/>\n', b)
        self.write('renders/map.webp', f'picture {n}', b)
        W.composed(b or self.b, since)

    def test_only_the_chosen_map_goes_and_the_checkout_stays_as_it_is(self):
        self.edit(1)
        self.edit(2, self.up)
        self.write('notes.txt', 'mine')
        self.write('reports/cartographer.md', 'mine')
        self.git('add', 'zones/230/1/map.svg')
        self.git('switch', '-qc', 'my-work')
        was = self.checkout()
        got = self.send(MAP)
        self.assertEqual(self.checkout(), was)
        self.assertEqual(self.branches(), [got['branch'], 'master'])
        self.assertEqual(self.paths(got['branch']), [f'zones/{MAP}/{n}' for n in ('labels.json', 'map.svg', 'renders/map.webp')])
        self.assertEqual(self.git('rev-parse', f'{got["branch"]}^', at=self.hub), self.git('rev-parse', 'master', at=self.hub))
        self.assertEqual(self.there(got['branch'], f'{MAP}/map.svg'), '<svg n="1"/>')

    def test_the_commit_has_the_login_and_the_no_reply_address_alone(self):
        self.edit(1)
        with mock.patch.dict(os.environ, {'GIT_AUTHOR_NAME': 'Real Name', 'GIT_COMMITTER_EMAIL': 'real@example.com'}):
            branch = self.send(MAP)['branch']
        self.assertEqual(self.git('log', '-1', '--format=%an|%ae|%cn|%ce', branch, at=self.hub), '|'.join(['Spalose', '7+Spalose@users.noreply.github.com'] * 2))
        raw = self.git('cat-file', 'commit', branch, at=self.hub)
        self.assertNotIn('eal', raw.replace('real-', ''))
        self.assertRegex(raw, r'committer .* \+0000\n')                           # not where the person lives

    def test_it_starts_from_the_newest_master(self):
        self.edit(1)
        self.on_master('230/1/labels.json', '{"labels": [], "by": "others"}\n')
        branch = self.send(MAP)['branch']
        self.assertIn('others', self.there(branch, '230/1/labels.json'))
        self.assertEqual(len(self.paths(branch)), 3)

    def test_the_page_of_github(self):
        self.edit(1)
        self.edit(2, self.up)
        got = self.send(MAP, UP)
        url = urllib.parse.urlsplit(got['url'])
        q = dict(urllib.parse.parse_qsl(url.query))
        self.assertEqual((url.netloc, url.path), ('github.com', f'/Remapster/Remapster/compare/master...{got["branch"]}'))
        self.assertEqual((q['expand'], q['labels'], q['title']), ('1', 'mapgen-pr', "2 maps changed by hand: Southern San d'Oria, The cellar"))
        self.assertIn('- The cellar #2 (230/1)', q['body'])
        self.assertNotIn('+', url.query)
        many = S._page('Remapster/Remapster', 'x', '200 maps', [f'Bostaunieux Oubliette #{n} (167/{n})' for n in range(200)])
        self.assertLessEqual(len(many), S.LONGEST)
        self.assertRegex(urllib.parse.unquote(many), r'- and \d+ more')

    def test_twice_is_one_branch_and_one_page(self):
        self.edit(1)
        first, was = self.send(MAP), self.git('for-each-ref', at=self.hub)
        self.on_master('230/1/labels.json', '{}\n')
        with mock.patch.object(S, '_commit') as made:
            self.assertEqual(self.send(MAP), first)
        made.assert_not_called()
        self.assertEqual(self.rows()[MAP]['sent'], {'url': first['url'], 'same': True})
        self.edit(2)
        self.assertEqual(self.rows()[MAP]['sent'], {'url': first['url'], 'same': False})
        self.assertNotEqual(self.send(MAP)['branch'], first['branch'])
        self.assertIn(was.split('\n')[0], self.git('for-each-ref', at=self.hub))       # the first is as it was

    def test_a_branch_that_came_meanwhile_is_not_written_over(self):
        self.edit(1)
        branch, was = self.send(MAP)['branch'], self.git('for-each-ref', at=self.hub)
        real = S._git
        with mock.patch.object(S, '_git', lambda repo, *a, **k: '' if 'ls-remote' in a else real(repo, *a, **k)), mock.patch.object(S.time, 'time', lambda: 2e9):
            self.refused('push did not work', MAP)
        self.assertEqual((self.git('for-each-ref', at=self.hub), branch in was), (was, True))

    def test_saved_and_not_composed_is_refused(self):
        self.edit(1)
        self.save(2)
        self.edit(3, self.up)
        self.assertEqual([r['state'] for r in self.rows().values()], ['saved', 'ready'])
        self.assertEqual(self.refused('', MAP, UP), "Southern San d'Oria (230/0) is saved but not composed. Compose it first.")
        self.refused('is being composed', UP, busy=lambda: {UP})

    def test_composed_without_a_name(self):
        for n, state in ((1, 'saved'), (2, 'ready')):
            self.write('labels.json', f'{{"labels": [], "n": {n}}}')
            if state == 'ready':
                self.write('map.svg', '<svg n="1"/>')
                self.write('renders/map.webp', 'x')
            self.assertEqual(self.rows()[MAP]['state'], state)

    def test_remarks_need_no_compose(self):
        self.write('decorator.feedback.json', '{"items": []}\n')
        self.assertEqual(self.paths(self.send(MAP)['branch']), ['zones/230/0/decorator.feedback.json'])

    def test_changed_on_master_is_refused(self):
        self.edit(1)
        for name in ('labels.json', 'drawing.svg'):                # also what the editor does not write: the picture would be of the old one
            with self.subTest(name):
                self.on_master(f'{MAP}/{name}', f'<svg other="{name}"/>')
                self.refused('was changed on GitHub since your copy', MAP)

    def test_a_refused_map_leaves_nothing_in_git(self):
        self.save(1)
        blob = W.blob(os.path.join(self.b.zone, 'labels.json'))
        self.refused('not composed', MAP)
        self.assertEqual(W._sent(self.repo, {blob}), set())              # or a change that is dropped later would count as sent

    def test_a_change_by_another_tool_is_refused(self):
        self.edit(1)
        self.write('drawing.svg', '<svg/>')
        self.refused('a change that is not from the editor: drawing.svg', MAP)

    def test_after_the_merge(self):
        self.edit(1)
        self.save(5, self.up)
        self.merge(self.send(MAP)['branch'])
        self.refused('is on GitHub already', MAP)
        self.edit(2)                                    # changed on, without a pull
        self.merge(self.send(MAP)['branch'])
        self.git('add', 'zones')                          # the way of docs/map-editor.md
        self.git('pull', '-q')
        self.assertEqual(list(self.rows()), [UP])
        self.assertIn('"n": 5', self.git('show', ':zones/230/1/labels.json'))

    def test_a_file_that_is_gone_goes(self):
        self.edit(1)
        os.remove(os.path.join(self.b.zone, 'compass.json'))
        self.assertIn('zones/230/0/compass.json', self.paths(self.send(MAP)['branch']))

    def test_no_connection_and_no_sign_in(self):
        self.edit(1)
        was, real = self.checkout(), subprocess.run
        for at in ('fetch', 'ls-remote', 'push'):
            for said, words in (("fatal: unable to access 'https://x:secret@github.com/': Could not resolve host: github.com", 'cannot be reached'),
                                ("fatal: could not read Username for 'https://github.com': terminal prompts disabled", 'did not let git in'),
                                ("remote: Permission to Remapster/Remapster.git denied to x.\nfatal: The requested URL returned error: 403", 'did not let git in'),
                                ("fatal: strange 'https://x:secret@github.com/'", f'git {at} did not work')):
                def run(cmd, **k):
                    return subprocess.CompletedProcess(cmd, 128, b'', said.encode()) if at in cmd else real(cmd, **k)
                with self.subTest(at + ': ' + words), mock.patch.object(S.subprocess, 'run', run), self.assertRaises(S.Cannot) as e:
                    self.send(MAP)
                self.assertIn(words, str(e.exception))
                self.assertNotIn('secret', str(e.exception))
        self.assertEqual((self.checkout(), self.branches(), self.rows()[MAP]['sent']), (was, ['master'], None))
        self.send(MAP)                                  # and then it works

    def test_a_connection_lost_after_the_push_finds_it_again(self):
        self.edit(1)
        real = S._git

        def lost(repo, *a, **k):
            out = real(repo, *a, **k)
            if 'push' in a:
                raise S.Cannot('lost')
            return out
        with mock.patch.object(S, '_git', lost), self.assertRaises(S.Cannot):
            self.send(MAP)
        there = self.branches()
        self.assertIn(self.send(MAP)['branch'], there)
        self.assertEqual(self.branches(), there)

    def test_what_is_missing_is_said(self):
        self.edit(1)
        with mock.patch.object(S.subprocess, 'run', side_effect=FileNotFoundError):
            self.assertRaisesRegex(S.Cannot, 'Git is not installed', self.send, MAP)
        self.refused('Choose at least one map')
        self.refused('not in this copy', '1/1')
        self.git('config', 'remote.origin.url', 'https://x:secret@example.com/a/b')
        self.refused('does not come from GitHub', MAP)
        osys.rmtree(os.path.join(self.repo, '.git'))
        with self.assertRaisesRegex(S.Cannot, 'no copy that git knows'):
            self.send(MAP)

    def test_the_address_of_the_repository(self):
        for url in ('https://github.com/Remapster/Remapster.git', 'https://github.com/Remapster/Remapster', 'https://a:b@github.com/Remapster/Remapster.git', 'git@github.com:Remapster/Remapster.git',
                    'ssh://git@github.com/Remapster/Remapster.git'):
            self.assertEqual(S.GITHUB.fullmatch(url)[1], 'Remapster/Remapster', url)
        self.assertIsNone(S.GITHUB.fullmatch('https://github.com.example.com/a/b'))


class Markers(GitHub, Case):
    def setUp(self):
        super().setUp()
        self.begin([{'map': m, 'name': m, 'line': None} for m in ('238/1', '238/2', '161/1', '138/1')])

    def test_the_markers_of_one_floor_go_without_those_of_the_other(self):
        self.move({'inn': [7.0, 8.0]})
        self.move({'restaurant': [1.0, 2.0]}, self.up)
        self.assertEqual({k: r['state'] for k, r in self.rows().items()}, {'238/1': 'ready', '238/2': 'ready'})
        self.on_master('238/markers.json', TOWN.replace('"x": 0.0, "y": 0.0', '"x": 0.0, "y": 3.5'))
        branch = self.send('238/2')['branch']
        want = TOWN.replace('"x": 0.0, "y": 0.0', '"x": 0.0, "y": 3.5').replace('"map": 2, "x": 10.0, "y": -20.125', '"map": 2, "x": 1.0, "y": 2.0')
        self.assertEqual((self.there(branch, '238/markers.json'), self.paths(branch)), (want, ['zones/238/markers.json']))
        self.on_master('238/markers.json', want.replace('"x": 5.5, "y": 6.0', '"x": 5.5, "y": 1.0'))
        self.refused('The markers of 238/1 (238/1) were changed on GitHub', '238/1')

    def test_the_same_marker_of_another_map_goes_along(self):
        b = Bundle('161/1', self.repo)
        self.move({'survival_guide': [370.0, -24.0]}, b)
        branch = self.send('161/1')['branch']
        self.assertEqual(self.paths(branch), ['zones/138/markers.json', 'zones/161/markers.json'])
        for z in (138, 161):
            self.assertEqual(self.there(branch, f'{z}/markers.json'), self.text(z).strip())

    def test_moved_again_after_the_merge(self):
        self.move({'inn': [7.0, 8.0]})
        self.merge(self.send('238/1')['branch'])
        self.refused('on GitHub already', '238/1')
        self.move({'inn': [9.0, 8.0]})
        self.assertIn('"map": 1, "x": 9.0, "y": 8.0', self.there(self.send('238/1')['branch'], '238/markers.json'))


class Account(Repo):
    def ask(self, login, answer=None, error=None):
        def opened(request, timeout):
            self.asked.append(request)
            if error:
                raise error
            return io.BytesIO(json.dumps(answer).encode())
        with mock.patch.object(S.urllib.request, 'urlopen', opened):
            return S.account(self.repo, login)

    def setUp(self):
        super().setUp()
        self.asked = []

    def test_it_is_looked_up_once(self):
        self.assertIsNone(S.known(self.repo))
        self.assertEqual(self.ask(' @spalose ', {'login': 'Spalose', 'id': 7, 'type': 'User', 'email': 'x@example.com'}), ME)
        self.assertEqual((S.known(self.repo), self.ask('SPALOSE')), (ME, ME))
        self.assertEqual([r.full_url for r in self.asked], ['https://api.github.com/users/spalose'])
        self.assertEqual(self.asked[0].header_items(), [('User-agent', 'map-editor'), ('Accept', 'application/vnd.github+json')])

    def test_without_an_address_there_is_no_account(self):
        for login, answer, error, words in (('a b', None, None, 'no GitHub name'), ('', None, None, 'no GitHub name'), ('../x', None, None, 'no GitHub name'),
                                            ('nobody', None, urllib.error.HTTPError('', 404, '', {}, None), 'knows no account'), ('x', None, urllib.error.HTTPError('', 403, '', {}, None), 'Try again later'),
                                            ('x', None, urllib.error.URLError('off'), 'cannot be reached'), ('x', {'login': 'x', 'id': 1, 'type': 'Organization'}, None, 'no account of a person'),
                                            ('x', {'login': 'x\nauthor', 'id': 1, 'type': 'User'}, None, 'no account'), ('x', {}, None, 'cannot be reached')):
            with self.subTest(login), self.assertRaisesRegex(S.Cannot, words):
                self.ask(login, answer, error)
        self.assertIsNone(S.known(self.repo))


class Calls(Served):
    def test_the_calls(self):
        shown, sent = [], []
        self.editor.show = shown.append
        self.assertEqual(self.call('POST', '/api/send', {'maps': [MAP]}), (400, {'error': 'Say first which GitHub account is yours.'}))
        with mock.patch.object(S, 'account', return_value=ME) as ask:
            self.assertEqual(self.call('POST', '/api/account', {'login': 'Spalose'}), (200, ME))
        ask.assert_called_once_with(self.repo, 'Spalose')
        with mock.patch.object(S, 'known', return_value=ME), mock.patch.object(S, 'sendable', return_value=[]):
            self.assertEqual(self.call('GET', '/api/send'), (200, {'maps': [], 'account': ME}))
            self.assertEqual(self.call('POST', '/api/send', {'maps': MAP})[0], 400)
            with mock.patch.object(S, 'send', lambda *a: sent.append(a[3:5]) or {'url': 'https://x', 'branch': 'b', 'maps': a[3]}):
                self.assertEqual(self.call('POST', '/api/send', {'maps': [MAP]})[0], 200)
            with mock.patch.object(S, 'send', side_effect=S.Cannot('Not now.')):
                self.assertEqual(self.call('POST', '/api/send', {'maps': [MAP]}), (409, {'error': 'Not now.'}))
        self.assertEqual((shown, sent), (['https://x'], [([MAP], ME)]))


if __name__ == '__main__':
    unittest.main()
