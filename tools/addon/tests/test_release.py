"""The publish script: what it refuses, and that a draft is completed and not begun anew. GitHub and git are made up here."""
import contextlib
import io
import json
import os
import tempfile
import unittest
import zipfile
from unittest import mock

from tools.addon import packsjson, release

COMMIT, OTHER = 'a' * 40, 'b' * 40


class GitHub:
    """What `release.run` asks for."""
    def __init__(self):
        self.refuses, self.releases, self.tags, self.versions = False, [], [], {COMMIT: ('0.7.1', '2'), OTHER: ('0.7.1', '2')}

    def asset(self, path):
        with open(path, 'rb') as fh:
            return {'name': os.path.basename(path), 'digest': f'sha256:{packsjson.sha256(path)}', 'bytes': fh.read()}

    def run(self, *c):
        if c[0] == 'git':
            commit, path = c[2].split(':')
            code, maps = self.versions[commit]
            return f'version = "{code}"\n' if path.endswith('.toml') else maps + '\n'
        if c[1] == 'api':
            return json.dumps([self.releases if '/releases' in c[-1] else [{'name': t} for t in self.tags]], default=lambda b: None)
        what, tag = c[2], c[3]
        r = next((r for r in self.releases if r['tag_name'] == tag), None)
        if what in ('create', 'edit'):
            if what == 'create':
                r = {'tag_name': tag, 'draft': True, 'assets': [], 'html_url': 'there'}
                self.releases.append(r)
            if '--target' in c:
                if self.refuses:
                    raise release.Stop('gh release edit: HTTP 403: Resource not accessible by integration')
                r['commit'] = c[c.index('--target') + 1]
                return ''
            assert '--draft' in c
            with open(c[c.index('--notes-file') + 1], encoding='utf-8') as fh:
                r |= {'title': c[c.index('--title') + 1], 'notes': fh.read()}
        elif what == 'upload':
            for path in c[4:c.index('-R')]:
                r['assets'] = [a for a in r['assets'] if a['name'] != os.path.basename(path)] + [self.asset(path)]
        elif what == 'download':
            name = c[c.index('-p') + 1]
            with open(os.path.join(c[c.index('-D') + 1], name), 'wb') as fh:
                fh.write(next(a['bytes'] for a in r['assets'] if a['name'] == name))
        elif what == 'delete-asset':
            r['assets'] = [a for a in r['assets'] if a['name'] != c[4]]
        return ''


class Release(unittest.TestCase):
    def setUp(self):
        self.hub, self.said = GitHub(), io.StringIO()
        with open(release.NOTES, encoding='utf-8') as fh:
            text = fh.read()
        box = tempfile.TemporaryDirectory()
        self.addCleanup(box.cleanup)
        self.box = box.name
        self.notes = os.path.join(self.box, 'notes.md')
        with open(self.notes, 'w', encoding='utf-8') as fh:
            fh.write(text.replace(release.TO_WRITE, 'Something'))
        for p in (mock.patch.object(release, 'run', self.hub.run), mock.patch.object(release, 'NOTES', self.notes), contextlib.redirect_stdout(self.said)):
            p.__enter__()
            self.addCleanup(p.__exit__, None, None, None)

    def folder(self, *kinds, commit=COMMIT, maps=b'maps', says=None, number='2', **more):
        folder = tempfile.mkdtemp(dir=self.box)
        for kind in kinds:
            addon = kind in ('windower', 'ashita')
            name = f'remapster-0.7.1.{number}-{commit[:9]}-{kind}.zip' if addon else f'remapster-maps-{kind}-{number}.zip'
            with zipfile.ZipFile(os.path.join(folder, name), 'w') as z:
                z.writestr('remapster-install.txt' if addon else 'pack/README.txt', f'of {says or commit[:9]}')
                z.writestr(release.SUMS_OF_MAPS, maps)
            packsjson.add(folder, commit, kind, 791, [name], **({'zones': 285} if addon else {}), **more)
        return folder

    def stops(self, why, *folders, test=False):
        with self.assertRaisesRegex(release.Stop, why):
            release.check(folders, test)

    def publish(self, *kinds, **more):
        release.draft([self.folder(*kinds, **more)], False)
        self.hub.releases[-1]['draft'] = False
        self.hub.tags.append(self.hub.releases[-1]['tag_name'])

    def test_all_is_well(self):
        release.check([self.folder('windower', 'ashita'), self.folder('png', 'svg')], False)
        self.assertIn('Not in these folders: dat', self.said.getvalue())

    def test_the_files(self):
        folder = self.folder('windower', 'svg')
        with open(os.path.join(folder, 'remapster-maps-svg-2.zip'), 'ab') as fh:
            fh.write(b'x')
        self.stops('not the file', folder)
        os.remove(os.path.join(folder, 'remapster-maps-svg-2.zip'))
        self.stops('missing', folder)
        folder = self.folder('windower')
        open(os.path.join(folder, 'old.zip'), 'w').close()
        self.stops('old.zip is not in', folder)
        self.stops('has no packs.json', tempfile.mkdtemp(dir=self.box))
        self.stops('there twice', self.folder('svg'), self.folder('svg'))

    def test_one_commit_and_one_version(self):
        self.stops('not all are of the same commit', self.folder('windower'), self.folder('png', commit=OTHER))
        self.stops('does not say', self.folder('svg', says='c' * 9))
        self.stops('should begin with', self.folder('svg', number='3'))

    def test_packs_of_a_few_maps(self):
        self.stops('only a part', self.folder('png', trial=True))
        release.check([self.folder('png', trial=True)], True)

    def test_numbers_that_are_out(self):
        self.publish('windower', 'ashita', 'dat')
        self.stops('released already', self.folder('windower'))
        release.check([self.folder('windower')], True)
        self.assertIn('without --test it would stop: 0.7.1.2 is released already', self.said.getvalue())
        # A fix with the same maps may have their number, one with others not. A pack of the same number has to be the same file.
        self.hub.versions[OTHER] = '0.7.2', '2'
        def fix(*kinds, **more):
            folder = self.folder(*kinds, commit=OTHER, **more)
            for p in (packs := packsjson.read(folder)):
                new = p['name'].replace('0.7.1', '0.7.2')
                os.rename(os.path.join(folder, p['name']), os.path.join(folder, new))
                p['name'] = new
            packsjson.write(folder, packs)
            return folder
        release.check([fix('windower')], False)
        self.stops('the maps are others than in v0.7.1.2', fix('windower', maps=b'new'))
        self.stops('has another remapster-maps-dat-2.zip', fix('dat'))
        self.hub.releases[0]['draft'] = True            # taken off the page again
        self.stops('the maps are others than in v0.7.1.2', fix('windower', maps=b'new'))

    def test_a_draft_is_completed(self):
        release.draft([self.folder('windower', 'ashita'), self.folder('png')], False)
        draft, = self.hub.releases
        self.assertEqual((draft['tag_name'], draft['title'], draft['commit']), ('v0.7.1.2', 'Remapster 0.7.1.2 beta', COMMIT))
        self.assertIn('791 maps in 285 zones', draft['notes'])
        self.assertNotIn('XIPivot', draft['notes'])
        self.assertNotIn('<!--', draft['notes'])
        release.draft([self.folder('dat')], False)
        self.assertEqual(len(self.hub.releases), 1)
        self.assertIn('XIPivot', draft['notes'])
        self.assertIn('791 maps in 285 zones', draft['notes'])
        files = {a['name']: a['bytes'].decode() for a in draft['assets'] if not a['name'].endswith('.zip')}
        self.assertEqual(len(files['SHA256SUMS'].splitlines()), 4)
        self.assertEqual([p['kind'] for p in json.loads(files['packs.json'])['packs']], ['windower', 'ashita', 'dat', 'png'])
        self.assertIn('--draft=false', self.said.getvalue())
        self.hub.versions[OTHER] = '0.7.1', '2'
        with self.assertRaisesRegex(release.Stop, 'the draft v0.7.1.2 is of commit a'):
            release.draft([self.folder('svg', commit=OTHER)], False)

    def test_an_upload_that_broke_off(self):
        folder = self.folder('windower', 'ashita')
        release.draft([folder], False)
        draft, = self.hub.releases
        draft['assets'] = [a for a in draft['assets'] if a['name'].endswith('-ashita.zip')]
        release.draft([folder], False)
        self.assertEqual(len(draft['assets']), 4)

    def test_a_draft_made_by_hand_stays_as_it_is(self):
        by_hand = {'tag_name': 'v0.7.1.2', 'draft': True, 'assets': [{'name': 'remapster-maps-svg-2.zip', 'digest': 'x'}], 'html_url': 'there', 'notes': 'x'}
        self.hub.releases = [dict(by_hand)]
        with self.assertRaisesRegex(release.Stop, 'this script did not make it'):
            release.draft([self.folder('windower')], False)
        self.assertEqual(self.hub.releases, [by_hand])

    def test_a_token_that_may_not_name_the_commit(self):
        self.hub.refuses = True
        release.draft([self.folder('windower')], False)
        self.assertEqual(len(self.hub.releases[0]['assets']), 3)
        self.assertIn(f'--target {COMMIT} --draft=false', self.said.getvalue())

    def test_notes_that_nobody_wrote(self):
        with open(self.notes, 'a', encoding='utf-8') as fh:
            fh.write(release.TO_WRITE)
        with self.assertRaisesRegex(release.Stop, 'what is new'):
            release.draft([self.folder('windower')], False)
        self.assertEqual(self.hub.releases, [])
        release.draft([self.folder('windower')], True)

    def test_a_trial_is_never_offered_for_publishing(self):
        release.draft([self.folder('windower', 'ashita')], True)
        self.assertEqual(self.hub.releases[0]['tag_name'], 'test-v0.7.1.2')
        self.assertTrue(self.hub.releases[0]['title'].startswith('TEST '))
        self.assertNotIn('--draft=false', self.said.getvalue())


if __name__ == '__main__':
    unittest.main()
