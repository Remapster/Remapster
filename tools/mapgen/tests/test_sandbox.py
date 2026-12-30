"""Build step 6: brief, agent-in (manifest, pins, the grep), agent-out and the viewer, on a synthetic map."""
import contextlib
import glob
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import numpy as np
from PIL import Image
from shapely.geometry import Point, box

from tools.mapgen import brief, imgio, notes, osys, review, sandbox, sandgit, session, zonefile
from tools.mapgen import notes as N
from tools.mapgen.bundle import Bundle, feature
from tools.mapgen.imgio import atomic_write
from tools.mapgen.tests import test_compose as TC
from tools.mapgen.tests.standin import SH, script, sh_path

HAVE_RSVG = shutil.which('rsvg-convert') is not None
HAVE_GIT = shutil.which('git') is not None

# The street of test_compose with its west wall open on an exit (20, 60 to 80) and an opening in the east wall for the door.
DRAWING = TC.HEAD + '''
<g id="floor-L0"><path class="rm-f-floor_built" d="M20,20 L220,20 L220,120 L20,120 Z"/></g>
<g id="walls"><path id="wall.out" class="rm-m-wall_built" d="M20,60 L20,20 L220,20 L220,68 M220,72 L220,120 L20,120 L20,80"/></g>
</svg>
'''
# The same street as the cartographer draws it: the area layout, in px (SPEC 25).
PX_FLOOR = '<rect id="floor-1" class="rm-f-floor_built" x="80" y="80" width="800" height="400"/>'
PX_DRAWING = f'''<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">
<g id="market-street" data-name="Market Street">
{PX_FLOOR}
<path id="wall-1" class="rm-s-wall_built" d="M80,240 L80,80 L880,80 L880,272 M880,288 L880,480 L80,480 L80,320"/>
</g>
</svg>
'''
HALF = PX_DRAWING.replace('width="800"', 'width="400"')


def make_map(repo, ornaments=True):
    """A synthetic map with every file agent-in links: data, height, texture and game maps, the brief."""
    b = Bundle(TC.KEY, repo=repo.root)
    fr = TC.soup.frame(theme_kind='town')
    fr['grid'] = TC.SIZE
    b.write_json(fr, 'frame.json')
    b.write_features([feature('walkable.0.a', 'walkable', box(20, 20, 220, 120), level=0, piece=0, h=[0, 6])],
                     'geometry', 'walkable.geojson')
    b.write_features([], 'geometry', 'edges.geojson')
    b.write_features([feature('zone_line.z1', 'zone_line', box(18, 60, 24, 80), rid='z1', dest_zone=2, angle=180.0,
                              role='departure'),
                      feature('door._1', 'door', box(219, 68, 221, 72), rid='_1', size=[2.0, 3.0, 4.0], world=[0.0, 0.0, 1.5]),
                      feature('marker.hand.homepoint_1.0', 'marker', Point(100, 70), marker='homepoint_1')],
                     'geometry', 'features.geojson')
    b.write_json({'levels': [{'level': 0, 'area_u2': 20000.0, 'pieces': 1, 'h': [0, 6]}], 'pieces': [],
                  'unreached': [{'component': 0, 'area_u2': 30.0, 'bbox': [300, 300, 310, 310], 'h': [9, 9]}],
                  'water': []}, 'geometry', 'summary.json')
    imgio.write_height(b.zone, 'heightmap.L0', TC.street(lambda x, y: np.where(x < 120, 0.0, 6.0)), {'level': 0})
    tex = np.zeros((TC.SIZE, TC.SIZE, 3), np.uint8)
    tex[..., 1] = 120
    for name in ('texturemap.L0', 'texturemap.full'):
        imgio.write_image(b.cache, name, tex, {'level': 0})
    game = np.full((512, 512, 4), 255, np.uint8)
    game[54, 102] = (255, 0, 0, 255)                       # the data's (100, 50), drawn 2 right and 4 down
    imgio.write_image(b.cache, 'gamemap', game, {'shift': {'px_2048': [8, 16], 'map_units': [2.0, 4.0]}})
    if ornaments:
        repo.settings()
        repo.ornaments({'format': 'remapster-ornaments/1', 'zone': 1, 'map': 1, 'generator': {},
                        'generated': [{'id': 'exit.zone_line:z1', 'type': 'exit', 'anchor': {'map': [10, 70]},
                                       'label': {'text': 'Out'}, 'source': {'kind': 'generated',
                                                                             'rule': 'exit.zone_line'}},
                                      {'id': 'agent:old', 'type': 'place', 'anchor': {'map': [50, 50]},
                                       'label': {'text': 'Old'}, 'source': {'kind': 'generated',
                                                                             'rule': 'mapgen.agent'}}],
                        'manual': [{'id': 'm1', 'type': 'note', 'anchor': {'map': [5, 5]}, 'label': {'text': 'x'},
                                    'source': {'kind': 'manual'}}],
                        'overrides': {'exit.zone_line:z1': {'label': {'text': 'Changed by hand'}}}})
    brief.build(b, repo.root)
    return b


class Sandbox(unittest.TestCase):
    def setUp(self):
        self.repo = TC.TempRepo().__enter__()
        self.repo.code()
        self.b = make_map(self.repo)
        self.folder = sandbox.build(self.b, self.repo.root, pin=False)

    def tearDown(self):
        sandbox._unlock(self.repo.root)
        self.repo.__exit__()

    def path(self, *p):
        return os.path.join(self.folder, *p)


@unittest.skipUnless(HAVE_GIT, 'needs git')
class GitTests(Sandbox):
    """A git repository in each sandbox (the owner, 2026-12-20): made at agent-in with everything as its first commit,
    what the role left committed at agent-out, kept over refreshes and a fresh start."""
    def git(self, *args):
        return subprocess.run(['git', '-C', self.folder, *args], capture_output=True, text=True).stdout

    def subjects(self):
        return self.git('log', '--format=%s').splitlines()

    def test_the_first_commit_holds_everything(self):
        self.assertEqual(self.subjects(), ['agent-in: r0 of the cartographer, as mg placed it'])
        files = self.git('ls-files').split()
        for rel in ('START.md', 'brief.md', 'MANIFEST.txt', 'skill/SKILL.md'):
            self.assertIn(rel, files)
        self.assertEqual(self.git('log', '--format=%an <%ae>').strip(), 'mg <mg@remapster.invalid>')
        self.assertEqual(self.git('config', 'user.name').strip(), 'mg')    # an agent's own commits too
        self.assertEqual(self.git('remote').strip(), '')                  # nothing to push to
        self.assertFalse(os.access(self.path('skill', 'SKILL.md'), os.W_OK))
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_mgs_pictures_stay_out_and_the_roles_files_go_in(self):
        """The pictures a command makes and can make again are left out (the owner, 2026-12-20 and 2026-12-21): those
        mg places, the cell pictures it cuts, compose's preview, the crops and sheets in views/, pictures drawn in
        scratch/. The files stay in the folder; everything the role writes by hand is committed."""
        pics = [rel for rel in os.listdir(self.folder) if rel.endswith(('.webp', '.png', '.npy'))]
        self.assertTrue(pics)
        self.assertFalse(set(pics) & set(self.git('ls-files').split()), pics)
        mg_made = [('views', 'cells', 'H-8', 'sheet.webp'), ('views', 'blocks', 'b1.png'), ('preview', 'map.png'),
                   ('preview', 'map.svg'), ('views', 'mine.png'), ('views', 'crop.json'), ('views', 'z', 'a.jpg'),
                   ('views', 'cells', 'index.json'), ('scratch', 'plot.png'), ('scratch', 'tools', '__pycache__', 'a.pyc')]
        mine = [('out', 'drawing.svg'), ('out', 'report.md'), ('scratch', 'try.py'), ('scratch', 'cut.svg'),
                ('scratch', 'walls.json'), ('views', 'report.md')]
        for parts in mg_made + mine:
            os.makedirs(self.path(*parts[:-1]), exist_ok=True)
            with open(self.path(*parts), 'w') as fh:
                fh.write(PX_DRAWING if parts[-1] == 'drawing.svg' else 'x')
        sandbox.take_out(self.b, self.repo.root)
        self.assertEqual(self.subjects()[0], 'agent-out: what the cartographer left after r0')
        files = set(self.git('ls-files').split())
        self.assertFalse({'/'.join(p) for p in mg_made} & files)
        self.assertLessEqual({'/'.join(p) for p in mine}, files)
        self.assertNotIn('views/cells/H-8/sheet.webp', self.git('log', '--all', '--name-only', '--format='))
        N.add_note(self.b, 'cartographer', {'id': 'gate', 'by': 'Akaden', 'kind': 'note', 'why': 'x',
                                            'text': 'The gate is open.'})
        sandbox.build(self.b, self.repo.root, pin=False)                          # a refresh: still out
        self.assertEqual(self.subjects()[0], 'inputs for r1')
        self.assertFalse(set(pics) & set(self.git('ls-files').split()))
        sandgit.commit(self.folder, 'r1: the sandbox as the cartographer gets it')     # as advance.launch
        self.git('reset', '--hard')                                               # an undo leaves mg's pictures
        self.assertTrue(all(os.path.exists(self.path(p)) for p in pics))
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_agent_out_commits_what_is_left_even_when_it_refuses(self):
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(PX_DRAWING.replace('</g>', ''))                          # does not parse
        with open(self.path('scratch', 'try.py'), 'w') as fh:
            fh.write('print(1)')
        with self.assertRaises(SystemExit):
            sandbox.take_out(self.b, self.repo.root)
        self.assertEqual(self.subjects()[0], 'agent-out: what the cartographer left after r0')
        self.assertIn('scratch/try.py', self.git('ls-files').split())
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(PX_DRAWING)
        self.assertEqual(sandbox.take_out(self.b, self.repo.root), ['drawing.svg'])
        self.assertEqual(len(self.subjects()), 3)
        self.assertFalse(os.path.exists(os.path.join(self.b.zone, '.git')))       # out/'s outputs only
        self.assertEqual(sandbox.take_out(self.b, self.repo.root), ['drawing.svg'])
        self.assertEqual(len(self.subjects()), 3)                                  # nothing new: no empty commit

    def test_a_refresh_and_a_fresh_start_keep_the_history(self):
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(PX_DRAWING)
        sandbox.take_out(self.b, self.repo.root)
        N.add_note(self.b, 'cartographer', {'id': 'gate', 'by': 'Akaden', 'kind': 'note', 'why': 'x',
                                            'text': 'The gate is open.'})
        sandbox.build(self.b, self.repo.root, pin=False)                          # a resume: new inputs
        self.assertEqual(self.subjects()[0], 'inputs for r1')
        self.assertIn('cartographer.feedback.json', self.git('show', '--name-only', '--format=', 'HEAD').split())
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])
        os.makedirs(self.path('scratch', 'old'))
        with open(self.path('scratch', 'old', 'x.py'), 'w') as fh:
            fh.write('x')
        sandbox.build(self.b, self.repo.root, pin=False, force=True)
        subjects = self.subjects()
        self.assertEqual(subjects[0], 'agent-in: r2 of the cartographer starts over from nothing')
        self.assertEqual(subjects[-1], 'agent-in: r0 of the cartographer, as mg placed it')
        self.assertNotIn('scratch/old/x.py', self.git('ls-files').split())        # gone, and in the history
        self.assertEqual(self.git('show', 'HEAD~1:scratch/old/x.py'), 'x')

    def test_an_undo_of_the_whole_folder_after_the_launch(self):
        """mg commits just before it starts the role, after its last writes (START.md, MANIFEST.txt, the cells): a
        `git reset --hard` or `git stash` by the agent then leaves a sandbox agent-out takes."""
        from tools.mapgen import advance
        N.add_note(self.b, 'cartographer', {'id': 'gate', 'by': 'Akaden', 'kind': 'note', 'why': 'x', 'text': 'Open.'})
        sandbox.build(self.b, self.repo.root, pin=False)                          # a refresh: new inputs
        sandbox.set_start(self.b, 'cartographer', self.folder, self.repo.root)

        class Launcher(advance.ByHand):
            def launch(self, *a):
                pass
        advance.launch(self.b, 'cartographer', Launcher(), [], self.repo.root)
        self.assertEqual(self.git('status', '--porcelain'), '')
        self.assertEqual(self.subjects()[0], 'r1: the sandbox as the cartographer gets it')
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(PX_DRAWING)
        self.git('stash', '-u')
        self.git('reset', '--hard')
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])
        self.git('stash', 'pop')
        self.assertEqual(sandbox.take_out(self.b, self.repo.root), ['drawing.svg'])

    def test_l11_looks_into_the_history(self):
        """An art file committed and deleted stays in the history; one in .git/ too; a .git that is a link is no
        repository of the sandbox's."""
        with open(self.path('scratch', 'art.svg'), 'w') as fh:
            fh.write('x')
        sandgit.commit(self.folder, 'oops')
        os.remove(self.path('scratch', 'art.svg'))
        sandgit.commit(self.folder, 'gone')
        self.assertIn('scratch/art.svg (in the .git history): an art file',
                      sandbox.verify(self.folder, self.repo.root, pin=False))
        with open(self.path('.git', 'art.webp'), 'w') as fh:
            fh.write('x')
        self.assertIn('.git/art.webp: an art file', sandbox.verify(self.folder, self.repo.root, pin=False))
        other = tempfile.mkdtemp(dir=self.repo.root)
        shutil.move(self.path('.git'), os.path.join(other, '.git'))
        os.symlink(os.path.join(other, '.git'), self.path('.git'))
        self.assertIn(".git: .git is a link, not the sandbox's own repository",
                      sandbox.verify(self.folder, self.repo.root, pin=False))
        self.assertIsNone(sandgit.commit(self.folder, 'into the other'))
        self.assertIsNone(sandgit.init(self.folder, 'into the other'))

    def test_a_fresh_start_stopped_half_way_keeps_the_history(self):
        aside = os.path.join(self.b.root, '.agent-in.git')
        shutil.move(self.path('.git'), aside)                                     # as a --force stopped there
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertFalse(os.path.exists(aside))
        self.assertEqual(self.subjects()[-1], 'agent-in: r0 of the cartographer, as mg placed it')

    def test_a_fresh_start_deletes_nothing_it_could_not_commit(self):
        """A git that was killed leaves an index.lock, and every later commit fails: the old sandbox is set aside whole."""
        kept = [os.path.join(self.b.root, f'agent-in.not-committed-{n}') for n in (1, 2)]
        for folder in kept:
            with open(self.path('scratch', 'mine.py'), 'w') as fh:
                fh.write(folder)
            open(self.path('.git', 'index.lock'), 'w').close()
            with self.assertLogs('tools.mapgen', 'WARNING') as said:
                sandbox.build(self.b, self.repo.root, pin=False, force=True)
            self.assertIn(f'it is kept, whole, in {folder}', said.output[-1])
            self.assertIn(folder, session.load(self.b)['warnings'][-1]['what'])
            with open(os.path.join(folder, 'scratch', 'mine.py')) as fh:
                self.assertEqual(fh.read(), folder)
            self.assertTrue(os.path.exists(os.path.join(folder, '.git', 'HEAD')))      # with its history
            self.assertFalse(os.path.exists(self.path('scratch', 'mine.py')))
            self.assertEqual(self.subjects(), [self.subjects()[0]])                     # and the new one can commit again
            self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])
        sandbox.build(self.b, self.repo.root, pin=False, force=True)
        self.assertEqual(sorted(n for n in os.listdir(self.b.root) if 'not-committed' in n), [os.path.basename(x) for x in kept])

    def test_a_fresh_start_stopped_while_it_deleted_the_old_one(self):
        """What was left of the old sandbox had been committed: it goes, and nothing is set aside."""
        shutil.move(self.path('.git'), os.path.join(self.b.root, '.agent-in.git'))
        sandbox.build(self.b, self.repo.root, pin=False, force=True)
        self.assertFalse([n for n in os.listdir(self.b.root) if 'not-committed' in n])
        self.assertEqual(self.subjects()[-1], 'agent-in: r0 of the cartographer, as mg placed it')

    def test_the_archive_keeps_it(self):
        import tarfile
        from tools.mapgen import archive as A
        session.update_run(self.b, 'cartographer', end='then')
        p = A.archive(self.b, today='2026-12-20', force=True)
        with tarfile.open(p) as tf:
            self.assertTrue(any(n.endswith('/agent-in/.git/HEAD') for n in tf.getnames()))


class BriefTests(Sandbox):
    def test_facts(self):
        with open(brief.path(self.b)) as fh:
            text = fh.read()
        for want in ('| z1 |', '| _1 |', 'homepoint_1', '(8, 16) px', '`gamemap` types are moved by it',
                     'Type: **city**. Most walls are built', '4 px per yalm', '(400, 280)', '| 0 | 20000.0 |'):
            self.assertIn(want, text)
        self.assertNotIn('map unit', text)
        self.assertIsNone(sandbox.TRACES.search(text))
        self.assertEqual(text, brief.text(self.b, self.repo.root))             # deterministic

    def test_nothing_past_a_residential_exit(self):
        """A residential zone line leads to the Mog House, not a road: the brief asks for no `context` past it."""
        feats = self.b.read_features('geometry', 'features.geojson')
        home = feature('zone_line.zmru', 'zone_line', box(296, 300, 300, 310), rid='zmru', dest_zone=1, angle=0.0,
                       role='residential')
        self.b.write_features(feats + [home], 'geometry', 'features.geojson')
        summary = self.b.read_json('geometry', 'summary.json')
        summary['unreached'][0]['component'] = 0                              # as the walkable stage writes both
        self.b.write_json(summary, 'geometry', 'summary.json')
        walk = self.b.read_features('geometry', 'walkable.geojson')
        self.b.write_features(walk + [feature('unreached.0.a', 'unreached', box(*summary['unreached'][0]['bbox']), level=0,
                                              component=0, h=summary['unreached'][0]['h'])], 'geometry', 'walkable.geojson')
        text = brief.text(self.b, self.repo.root)
        self.assertIn('| zmru | the Mog House (residential) |', text)
        self.assertIn('Floor past the residential exit zmru', text)
        self.assertIn('draw nothing past it', text)
        self.assertNotIn('Floor past exit zmru', text)

    def test_handoffs_and_answers(self):
        """Tooling plan C.2: the brief prints what the surveyor and the cartographer hand to later roles, and one line
        per finding that was answered or settled; an entry for an earlier role or the reviewer is in round.json only."""
        from tools.mapgen import findings as F, notes as N
        N.add_note(self.b, 'cartographer', {'id': 'gate', 'by': 'owner', 'kind': 'note', 'why': 'x',
                                            'text': 'Keep the gate open.'})
        N.record_run(self.b, 'surveyor', 'run', [
            {'id': 'deck', 'text': 'the deck at (100, 50) hides a room'},
            {'id': 'stall', 'for': ['decorator'], 'text': 'a stall'}, {'id': 'cost', 'for': ['owner'], 'text': 'slow'}])
        N.record_run(self.b, 'cartographer', 'run', [
            {'id': 'trim', 'for': ['surveyor'], 'text': 'cut the roof', 'units': 'px', 'meant': True},
            {'id': 'isle', 'text': 'nobody gets there', 'units': 'px', 'meant': True, 'applies_to': {'box': [4, 8, 40, 80]}},
            {'id': 'look', 'for': ['reviewer', 'decorator'], 'text': 'the nook', 'units': 'px'}])
        N.record_run(self.b, 'decorator', 'run', [{'id': 'wall', 'text': 'a wall crosses the gate', 'units': 'px'}])
        doc = F.new('1')
        new = {'role': 'cartographer', 'cell': 'H-8/b3', 'severity': 'medium', 'category': 'missing'}
        F.merge_delta(doc, {'new': [{**new, 'text': 'The wall stops short. ' + 'More words. ' * 40},
                                    {**new, 'text': 'No ledge.'}, {**new, 'text': 'A loose end.'}]}, 1, 1)
        F.add_replies(doc, 'cartographer', [{'id': 'F001', 'reply': 'fixed', 'text': 'Joined it. And more.'},
                                            {'id': 'F002', 'reply': 'question', 'text': 'Which one?'}], 1, 1)
        F.merge_delta(doc, {'new': [], 'changes': [{'id': 'F001', 'status': 'fixed', 'why': 'joined'},
                                                   {'id': 'F003', 'status': 'withdrawn', 'why': 'not there'}]}, 1, 2)
        F.add_replies(doc, 'cartographer', [{'id': 'F003', 'reply': 'refused', 'text': 'It is joined.'}], 1, 2)
        F.person(doc, 'F002', 'Spalose', 'The east one.')
        F.save(self.b, doc)
        text = brief.text(self.b, self.repo.root)
        self.assertIn('**gate** (note', text)
        handed = text[text.index('## Handed on'):text.index('## Open findings already answered')]
        self.assertIn('- **deck** (surveyor; ', handed)
        self.assertIn('the deck at (400, 200) hides a room', handed)                # in px
        self.assertIn('- **stall** (surveyor for the decorator; ', handed)
        self.assertIn('- **look** (cartographer for the decorator; ', handed)
        self.assertRegex(handed, r'- \*\*isle\*\* \(cartographer; box \[4(\.0)?, 8(\.0)?, 40(\.0)?, 80(\.0)?\]; meant; ')
        self.assertTrue(N.handoffs_to_reviewer(self.b)[0]['meant'])            # svgq reach reads both
        for x in ('cost', 'trim', 'wall'):
            self.assertNotIn(f'**{x}**', text)
        self.assertIn('- F002 (cartographer, H-8/b3, open): No ledge. / cartographer, question: Which one? / '
                      'an editor: The east one.', text)
        self.assertIn('- F001 (cartographer, H-8/b3, fixed): The wall stops short. / cartographer, fixed: Joined it. / '
                      'reviewer: joined', text[text.index('## Done'):])
        self.assertNotIn('More words', text)
        self.assertNotIn('F003', text)                       # withdrawn: nothing to keep (230's brief had 9 of 12)
        self.assertIsNone(sandbox.TRACES.search(text))
        self.assertEqual([(x['from'], x['id']) for x in N.handoffs_to_reviewer(self.b)],
                         [('cartographer', 'trim'), ('cartographer', 'look'), ('decorator', 'wall')])

    def test_no_shift_stands_out(self):
        game, _ = imgio.read_image(self.b.cache, 'gamemap')
        imgio.write_image(self.b.cache, 'gamemap', game, {'shift': None})
        text = brief.text(self.b, self.repo.root)
        self.assertIn('No shift against the data stands out', text)
        self.assertNotIn('Measured against the data', text)


class AgentInTests(Sandbox):
    def test_files(self):
        man = sandbox.read_manifest(self.folder)
        for rel in ('skill/SKILL.md', 'ximap.py', 'brief.md', 'frame.json', 'exits.json', 'features.geojson', 'drawing.svg', 'style/stencils.json',
                    'heightmap.L0.webp', 'texturemap.L0.webp', 'texturemap.full.json',
                    'gamemap.webp', 'style/tokens.css', 'style-guide/index.html', 'style-guide/city.html', 'style/stencils/tower.svg'):
            self.assertIn(rel, man, rel)
        self.assertTrue(man['skill/SKILL.md']['blob'])
        self.assertIsNone(man['brief.md']['blob'])
        for name in sandbox.WITHHELD:                                          # the floor stays out of sandboxes
            self.assertNotIn(name, man)
            self.assertFalse(os.path.exists(self.path(name)))
        self.assertFalse(any('art' in rel.split('/')[-1].split('.')[0] for rel in man))
        sizes = json.load(open(self.path('style', 'stencils.json')))
        self.assertIn('tower', sizes)
        self.assertEqual((sizes['ship-ferry']['live'], 'live' in sizes['tower']), ('ship', False))
        sprite = open(self.path('style', 'stencils', 'stencils.svg')).read()
        self.assertIn('id="rm-tower"', sprite)
        for name in sandbox.NO_STENCILS:                                       # the map draws none of these
            self.assertNotIn(f'style/stencils/{name}.svg', man)
            self.assertNotIn(name, sizes)
            self.assertNotIn(f'rm-{name}', sprite)
            self.assertNotIn(f'>{name}<', sprite)
        for name in ('burrow-door-south-west', 'banner-sandoria', 'ship-ferry'):               # specialized: not in the gallery, so to be found by searching
            self.assertIn(f'Use: {sizes[name]["use"]}', open(self.path('style', 'stencils', f'{name}.svg')).read())
            self.assertIn(f'rm-{name}', sprite)
        self.assertFalse([rel for rel in man if 'stencil-gallery' in rel])     # for the decorator and the reviewer
        for d in sandbox.WRITABLE:
            self.assertTrue(os.access(self.path(d), os.W_OK), d)
        self.assertFalse(os.access(self.path('brief.md'), os.W_OK))
        if not osys.WINDOWS:                                                   # where a folder can be read-only
            self.assertFalse(os.access(self.path('style'), os.W_OK))
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_copies_and_writers(self):
        """Placed files are read-only copies: the original keeps its mode, and a writer replaces it alone."""
        orig = os.path.join(self.b.zone, 'heightmap.L0.json')
        self.assertNotEqual(os.stat(orig).st_ino, os.stat(self.path('heightmap.L0.json')).st_ino)    # a copy
        self.assertTrue(os.access(orig, os.W_OK))
        self.assertFalse(os.access(self.path('heightmap.L0.json'), os.W_OK))
        atomic_write(orig, '{}')
        with open(self.path('heightmap.L0.json')) as fh:
            self.assertNotEqual(fh.read(), '{}')                             # the sandbox keeps its copy

    def test_extracted_layers_replace_the_level_maps(self):
        """With the replay in the cache's extract/, agent-in places its layer maps and traced wall lines, not the level
        maps or texturemap.full."""
        ex = self.b.extract
        os.makedirs(ex)
        h = TC.street(lambda x, y: np.where(x < 120, 0.0, 6.0))
        imgio.write_height(ex, 'heightmap.ground', h, {'layer': 'ground', 'range': {'floor': [0.0, 6.0]}})
        imgio.write_image(ex, 'texturemap.ground', np.zeros((TC.SIZE, TC.SIZE, 3), np.uint8), {'layer': 'ground'})
        from tools.mapgen.geolines import clean, walls
        with open(os.path.join(ex, 'walls.svg'), 'w', encoding='utf-8') as fh:
            fh.write(walls.svg([('ground', [clean.Line([(100, 100, 0.0), (900, 100, 0.0)])])]))
        folder = sandbox.build(self.b, self.repo.root, pin=False, force=True)
        man = sandbox.read_manifest(folder)
        self.assertEqual(sandbox.verify(folder, self.repo.root, pin=False), [])
        for rel in ('heightmap.ground.webp', 'heightmap.ground.json', 'texturemap.ground.webp', 'gamemap.webp',
                    'walls.svg'):
            self.assertIn(rel, man)
        for rel in ('heightmap.L0.webp', 'texturemap.L0.webp', 'texturemap.full.webp'):
            self.assertNotIn(rel, man)
        r = subprocess.run([sys.executable, os.path.join(folder, 'ximap.py'), 'types'], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('yes: ground', r.stdout)
        self.assertRegex(r.stdout, r'walls\[:layer\] .*\n +yes: ground')

    def test_cartographer_notes_are_placed_briefed_and_leak_checked(self):
        """SPEC 18: cartographer.feedback.json goes into agent-in, the brief prints it, the room it excludes is not in
        the Rooms table, and a note that mentions the art fails verify."""
        self.b.write_features(self.b.read_features('geometry', 'walkable.geojson') + [
            feature('interior.0.r', 'interior', box(150, 30, 170, 50), level=0, sub_area=466, h=[6, 7])],
            'geometry', 'walkable.geojson')
        doc = {'format': 'remapster-feedback/1', 'role': 'cartographer', 'remarks': [
            {'id': 'house', 'by': 'owner', 'at': '2026-12-15', 'kind': 'exclude', 'applies_to': {'sub_area': 466},
             'text': 'Leave out the cutscene house.', 'why': 'its door never opens'}]}
        with open(os.path.join(self.b.zone, 'cartographer.feedback.json'), 'w') as fh:
            json.dump(doc, fh)
        brief.build(self.b, self.repo.root)
        folder = sandbox.build(self.b, self.repo.root, pin=False, force=True)
        self.assertIn('cartographer.feedback.json', sandbox.read_manifest(folder))
        with open(os.path.join(folder, 'brief.md')) as fh:
            text = fh.read()
        self.assertIn('**house** (exclude; sub_area 466; 2026-12-15): Leave out the cutscene house.', text)
        self.assertNotIn('| 466 |', text)
        with open(os.path.join(self.b.zone, 'surveyor.status.json'), 'w') as fh:     # SPEC 21: the surveyor's handoff
            json.dump({'format': 'remapster-status/2', 'role': 'surveyor', 'handoff': [
                {'id': 'sealed', 'by': 'surveyor', 'at': '2026-12-15', 'text': 'room 466 is sealed',
                 'applies_to': {'sub_area': 466}},
                {'id': 'leaky', 'by': 'surveyor', 'at': '2026-12-15', 'text': 'as the art shows'}]}, fh)
        folder = sandbox.build(self.b, self.repo.root, pin=False, force=True)
        with open(os.path.join(folder, 'brief.md')) as fh:
            text = fh.read()
        self.assertIn('**sealed** (surveyor; sub_area 466; 2026-12-15): room 466 is sealed', text)
        self.assertIn('1 left out: they fail the leak check', text)
        doc['remarks'][0]['text'] = 'The art draws it.'
        atomic_write(os.path.join(self.b.zone, 'cartographer.feedback.json'), json.dumps(doc))
        with self.assertRaises(SystemExit):
            sandbox.build(self.b, self.repo.root, pin=False, force=True)

    def test_the_walkable_floor_is_an_input(self):
        """walkable.geojson (Akaden, 2026-12-20): its walkways and rooms in px, and a picture per level; the checks'
        floor (edges.geojson) stays out."""
        man = sandbox.read_manifest(self.folder)
        self.assertIn('walkable.floor-L0.png', man)
        with open(self.path('walkable.geojson')) as fh:
            doc = json.load(fh)
        self.assertEqual({f['properties']['kind'] for f in doc['features']} - {'walkable', 'interior'}, set())
        self.assertEqual(doc['features'][0]['geometry']['coordinates'][0][0], [880, 80])     # map units (220, 20) x 4
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])
        os.chmod(self.folder, 0o755)
        with open(self.path('edges.geojson'), 'w') as fh:
            fh.write('{}')
        self.assertTrue(any('edges.geojson' in p for p in sandbox.verify(self.folder, self.repo.root, pin=False)))

    def test_the_unseen_walls_are_an_input_when_there(self):
        """stops.geojson (SPEC 53) in px, with its picture, for the roles in px. A map from before it has none."""
        self.assertFalse(os.path.exists(self.path('stops.geojson')))
        line = {'type': 'LineString', 'coordinates': [[230, 30], [230, 60]]}
        self.b.write_features([{'type': 'Feature', 'id': 'drop.0.a', 'geometry': line,
                                'properties': {'kind': 'drop', 'stops': 'from the right', 'down_to': 'W'}}], 'geometry', 'stops.geojson')
        bare = sandbox.walkable_pictures(self.b.read_json('geometry', 'walkable.geojson'))[0]
        for role, there in (('cartographer', True), ('surveyor', False)):
            placed = {}
            with tempfile.TemporaryDirectory() as d:
                sandbox._walkable_files(self.b, sandbox.ROLES[role], d, placed)
                self.assertEqual({'stops.geojson', 'stops.png'} <= set(placed), there)
                if there:
                    with open(os.path.join(d, 'stops.geojson')) as fh:
                        doc = json.load(fh)
        self.assertEqual(doc['features'][0]['geometry']['coordinates'], [[920, 120], [920, 240]])
        im = sandbox.stops_picture(doc, bare)
        blue = [x for x in range(905, 935) if im.getpixel((x, 123)) == (20, 70, 220)]          # a stroke, to the low side
        self.assertEqual((min(blue), max(blue)), (913, 921))

    def test_frame_and_exits(self):
        with open(self.path('frame.json')) as fh:
            fr = json.load(fh)
        self.assertNotIn('art_style', fr['params'])
        self.assertNotIn('client_style', fr['params'])
        self.assertIn('theme_kind', fr['params'])
        self.assertFalse(os.path.exists(self.path('style', 'style-sheet.md')))
        man = sandbox.read_manifest(self.path())
        pages = {'index', 'walls', 'floor', 'exits', 'city'}                    # the cartographer's
        self.assertEqual({r for r in man if r.startswith('style-guide/')},
                         {f'style-guide/{p}.html' for p in pages} | {f'style-guide/sheets/{p}.png' for p in pages})
        self.assertTrue(man['style-guide/city.html']['blob'])                    # pinned, so it may name an editor
        with open(self.path('style', 'tokens.css')) as fh:
            self.assertNotRegex(fh.read(), 'floor_edge|rm-f-pit|mountain_wash|edge_glow|water_city')           # the stencils' shading
        with open(self.path('exits.json')) as fh:
            ex = json.load(fh)
        self.assertEqual([o['id'] for o in ex['exits']], ['exit.zone_line:z1'])
        self.assertEqual(ex['exits'][0]['label']['text'], 'Out')               # no overrides

    def test_exit_zone_names_resolved(self):
        """exits.json gives each zone name as its text, as compose names it, so svgq reads exits like any label."""
        repo = tempfile.mkdtemp()
        self.addCleanup(osys.rmtree, repo)
        os.makedirs(os.path.join(repo, 'zones'))
        with open(os.path.join(repo, 'zones', 'world.json'), 'w') as fh:
            fh.write('{"regions": [], "other": [{"zone": 100, "name": "West Ronfaure"}]}')
        doc = {'exits': [{'id': 'exit.zone_line:a', 'label': {'text': {'key': 'zone.name', 'args': {'zone': 100}}}},
                         {'id': 'exit.zone_line:b', 'label': {'text': {'key': 'zone.name', 'args': {'zone': 7}}}},
                         {'id': 'exit.residential:c', 'label': {'text': {'key': 'exit.residential'}}}]}
        out = sandbox._px_exits(doc, {}, repo)
        self.assertEqual([o['label']['text'] for o in out['exits']],
                         ['West Ronfaure', 'Zone 7', {'key': 'exit.residential'}])

    def test_first_run_and_force(self):
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(DRAWING)
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write('<svg/>')
        folder = sandbox.build(self.b, self.repo.root, pin=False, force=True)     # --force: start over
        self.assertTrue(os.path.exists(os.path.join(folder, 'drawing.svg')))
        # out/ starts with a writable copy of the drawing to start from (SPEC 29)
        self.assertEqual(os.listdir(os.path.join(folder, 'out')), ['drawing.svg'])
        seed = os.path.join(folder, 'out', 'drawing.svg')
        self.assertTrue(os.access(seed, os.W_OK))
        self.assertFalse(os.access(os.path.join(folder, 'drawing.svg'), os.W_OK))
        with open(seed) as fh, open(os.path.join(folder, 'drawing.svg')) as fp:
            self.assertEqual(fh.read(), fp.read())
        with open(os.path.join(folder, 'MANIFEST.txt'), encoding='utf-8') as fh:
            self.assertIn('out/drawing.svg', [ln.split()[3] for ln in fh if ln.startswith('# seeded: ')])
        self.assertEqual(sandbox.verify(folder, self.repo.root, pin=False), [])
        self.assertFalse(hasattr(sandbox, 'holds_work'))                          # the done signal says it (B.2)

    def test_letters_in_a_picture_are_no_trace(self):
        """15/0: the code of a mask spelt the word. Beside a picture, in the same line too, a path is still found."""
        found = lambda s: bool(sandbox.TRACES.search(sandbox.EMBEDDED.sub(r'\1\2,', s)))
        picture = 'href="data:image/png;base64,iVBOR/pDP/aRT/+zp8&#10;/art/AA=="'
        for text in (picture, 'url(data:image/png;charset=x;base64,/art/)', 'data:image/svg+xml,%3Csvg/art/%3E'):
            self.assertFalse(found(text), text)
        for text in (f'{picture} href="addons/remapster/img/maps/15.png"', f'img/maps/15.png {picture}', 'data:image/png;base64,AA== the art',
                     'data:image/png;base64,AA,art.png', 'the data: art', "url('data:image/png;base64,AA') url('art.png')"):
            self.assertTrue(found(text), text)
        p = self.path('exits.json')
        for more, problems in ((picture, 0), (picture + ' img/maps/15.png', 1)):
            os.chmod(p, 0o644)
            with open(p, 'w', encoding='utf-8') as fh:
                fh.write(more)
            man = sandbox.read_manifest(self.folder)
            man['exits.json'].update(sha=sandbox.sha(p))
            self.assertEqual(len(sandbox.verify(self.folder, self.repo.root, pin=False, man=man)), problems)

    def test_wrappers_work_from_any_folder(self):
        """SPEC 29: mg, mgpy and xi in the sandbox, read and run, in the manifest; each runs from another folder."""
        man = sandbox.read_manifest(self.folder)
        for name in ('mg', 'mgpy', 'xi', *(('mg.cmd', 'mgpy.cmd', 'xi.cmd') if osys.WINDOWS else ())):
            p = self.path(name)
            self.assertIn(name, man)
            self.assertTrue(os.access(p, os.X_OK) and not os.access(p, os.W_OK), name)
        with open(self.path('xi')) as fh:
            text = fh.read()
        self.assertIn('REMAPSTER_REPO=', text)
        self.assertIn(sh_path(self.folder, 'ximap.py'), text)                 # / on Windows too: it is for Git Bash
        win = sandbox.wrapper_text('xi', 'C:\\runs\\agent-in', 'C:\\repo', cmd=True)
        self.assertIn('set "REMAPSTER_REPO=C:\\repo"\r\ncall "C:\\repo\\mgpy.cmd" "C:\\runs\\agent-in\\ximap.py" %*', win)
        self.assertTrue(win.endswith('exit /b %ERRORLEVEL%\r\n'))
        script(os.path.join(self.repo.root, 'mgpy'), 'echo "$REMAPSTER_REPO" "$@"')       # a stand-in for the repository's
        r = subprocess.run([*SH, self.path('xi'), 'types'], capture_output=True, text=True, cwd=tempfile.gettempdir())
        self.assertEqual(r.stdout.split(), [sh_path(os.path.abspath(self.repo.root)), sh_path(self.folder, 'ximap.py'), 'types'])
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_what_a_session_types_arrives_whole_through_git_bash(self):
        """gitbash.sh, which the repository's mg and mgpy read on Windows: only a path is rewritten, no SVG and no text. Here
        with a stand-in for cygpath, except on Windows."""
        here = tempfile.mkdtemp(dir=self.repo.root)
        script(os.path.join(here, 'cygpath'), 'echo "W:$3"')
        show = 'import json, sys; print(json.dumps(sys.argv[1:]))'
        script(os.path.join(here, 'run'), ('' if osys.WINDOWS else f'PATH="{here}:$PATH"\n') +
               f'. "{sh_path(TC.REPO, "tools", "mapgen", "gitbash.sh")}"\nexec "{sh_path(sys.executable)}" -c \'{show}\' "$@"')
        same = ['/>', '</g>', '<circle id="a" cx="1"/>', '{"op": "cut", "why": "a\'s $HOME `x`"}', 'walls:all,height', 'a+b', '', '/2', '//',
                'label.offset=[40,-12]', '--box=/a_b', 'two\nlines \\ "q"', 'é – 日本', '--at', '-8', '--text=</g>', '/q9/x', 'C:\\a\\b',
                '--why=/tmp/x: wrong?', '/tmp/a: is "this" <b>?', '/tmp/a\nand b', '/tmp/a|b', '--text=/tmp/*', '/c/x: wrong?', '--why=/c/x\nno more']
        paths = ['/tmp/x y.svg', '--into=/tmp/é.svg', '/dev/null']
        r = subprocess.run([*SH, os.path.join(here, 'run'), *same, *paths], capture_output=True, text=True, encoding='utf-8', stdin=subprocess.DEVNULL)
        got = json.loads(r.stdout or 'null') or self.fail(r.stderr)
        self.assertEqual(got[:len(same)], same)
        if not osys.WINDOWS:
            self.assertEqual(got[len(same):], ['W:/tmp/x y.svg', '--into=W:/tmp/é.svg', 'NUL'])
        else:
            self.assertRegex(' '.join(got[len(same):]), r'^[A-Z]:/.*/x y\.svg --into=[A-Z]:/.*/é\.svg NUL$')
            r = subprocess.run([*SH, os.path.join(here, 'run'), '/c/Windows/x.svg', '--into=/c/a b'], capture_output=True, text=True)
            self.assertEqual(json.loads(r.stdout), ['C:/Windows/x.svg', '--into=C:/a b'])

    def test_the_repository_wrappers_run_the_pinned_versions(self):
        """One list for all: every package of it with its version, and what runs these tests has them."""
        read = lambda *p: open(os.path.join(TC.REPO, *p), encoding='utf-8', newline='').read()
        rows = [x.partition(' ; ') for x in read('tools', 'mapgen', 'requirements.txt').splitlines() if not x.startswith('#')]
        self.assertLessEqual({only for _, _, only in rows}, {'', "sys_platform == 'win32'"})
        pins = dict(x.split('==') for x, _, only in rows if not only or osys.WINDOWS)
        self.assertLessEqual({'numpy', 'shapely', 'scipy', 'pillow', 'pyyaml', 'jsonschema', 'lxml', 'moderngl'}, set(pins))
        python = read('tools', 'mapgen', 'python-version')
        self.assertRegex(python, r'\A3\.\d+\.\d+\n\Z')
        for n in ('mg', 'mgpy', 'mg.cmd', 'mgpy.cmd'):
            text = read(n)
            self.assertRegex(text, r'--with-requirements "?\S*tools[/\\]mapgen[/\\]requirements\.txt|\$PINS/requirements\.txt', n)
            self.assertIn('python-version', text)
            self.assertIn('PYTHONUTF8=1', text)
            self.assertNotIn('--with ', text)
            self.assertEqual('\r\n' in text, n.endswith('.cmd'), n)
        r = subprocess.run([os.path.join(TC.REPO, 'mgpy.cmd' if osys.WINDOWS else 'mgpy'), '-c', 'import json, platform, sys; from importlib.metadata import version; '
                            'print(json.dumps([platform.python_version(), sys.flags.utf8_mode, {n: version(n) for n in sys.argv[1:]}]))',
                            *pins], capture_output=True, text=True, cwd=tempfile.gettempdir())
        self.assertEqual(r.returncode, 0, f'{r.stdout}\n{r.stderr}')
        self.assertEqual(json.loads(r.stdout), [python.strip(), 1, pins], r.stderr)

    def test_verify_finds(self):
        v = lambda: sandbox.verify(self.folder, self.repo.root, pin=False)
        with open(self.path('scratch', 'art.png'), 'wb') as fh:
            fh.write(b'x')
        self.assertTrue(any('art file' in p for p in v()))
        os.remove(self.path('scratch', 'art.png'))
        with open(self.path('notes.txt'), 'w') as fh:
            fh.write('hello')
        self.assertTrue(any('not placed' in p for p in v()))
        os.remove(self.path('notes.txt'))
        os.chmod(self.path('brief.md'), 0o644)
        with open(self.path('brief.md'), 'a') as fh:
            fh.write('the art shows a bridge\n')
        problems = v()
        self.assertTrue(any('changed since' in p for p in problems))
        self.assertTrue(any('"art"' in p for p in problems))

    def test_the_hand_drawn_maps_and_their_crops(self):
        """The guards know the folder that a checkout of old has the maps in (refs.ART_DIR), that of their crops and that of the addon's
        hand-drawn routes."""
        from tools.mapgen import refs
        drawn = ['assets/examples/style/map-sandoria.jpg', 'assets/examples/ornaments/compass.jpg', 'addons/remapster2/routes/7-0.png']
        for rel in drawn:
            self.assertTrue(os.path.exists(os.path.join(TC.REPO, rel)), rel)
        for rel in (f'{refs.ART_DIR}/245.png', *drawn):
            self.assertIsNotNone(sandbox.TRACES.search(f'see {rel}'), rel)
            at = self.path('scratch', *rel.split('/'))
            os.makedirs(os.path.dirname(at))
            with open(at, 'wb') as fh:
                fh.write(b'x')
            self.assertEqual([p for p in sandbox.verify(self.folder, self.repo.root, pin=False) if 'art file' in p],
                             [f'scratch/{rel}: an art file in the sandbox'])
            self.assertEqual(sandbox._bad_names([f'scratch/{rel}'], 900), [(f'scratch/{rel}', 'an art file')])
            shutil.rmtree(self.path('scratch', rel.split('/')[0]))

    def test_no_role_is_given_a_hand_drawn_map(self):
        """No document of a role comes from their folders, and no file of its sandbox is one of their crops or a hand-drawn route."""
        from tools.mapgen import refs
        drawn = {sandbox.git_blob(p) for at in ('assets/examples/style', 'assets/examples/ornaments', 'addons/remapster2/routes')
                 for p in glob.glob(os.path.join(TC.REPO, at, '*.*'))}
        self.assertGreater(len(drawn), 20)
        for role, R in sandbox.ROLES.items():
            self.assertFalse([s for _, s in R.docs(TC.REPO) if refs.ART_DIR in s or any(d in s for d in sandbox.DRAWN)], role)
        for d, _, files in os.walk(self.folder):
            for n in files:
                self.assertNotIn(sandbox.git_blob(os.path.join(d, n)), drawn, n)

    def test_traces(self):
        hit = sandbox.TRACES.search
        for s in ('the art', 'ART.', 'see img/maps/245.png', 'see addons/remapster/img/maps/245.png',
                  'assets/examples/style/map-sandoria.jpg', 'addons/remapster2/routes/7-0.png', 'addons/remapster2/routes/7-0.svg', 'ref/art.png', 'rule mapgen.agent',
                  "Spalose's art", '/home/Spalose/addons/remapster/img/maps/245.png'):
            self.assertIsNotNone(hit(s), s)
        for s in ('art_style', 'start', 'party', 'artisan', 'cartography', 'heart', 'Spalose', 'as Spalose said',
                  '/home/Spalose/mapgen/runs/900/0/agent-in'):
            self.assertIsNone(hit(s), s)

    def test_an_editors_name_in_the_path(self):
        """Spalose runs mapgen from a folder of that name: the sandbox builds, verifies and is taken out; an art file in it
        is still refused."""
        with tempfile.TemporaryDirectory() as home:
            os.makedirs(os.path.join(home, 'Spalose'))
            with mock.patch.object(tempfile, 'tempdir', os.path.join(home, 'Spalose')), TC.TempRepo() as repo:
                repo.code()
                b = make_map(repo)
                folder = sandbox.build(b, repo.root, pin=False)
                self.assertIn('/Spalose/', os.path.abspath(folder).replace(os.sep, '/'))
                self.assertEqual(sandbox.verify(folder, repo.root, pin=False), [])
                with open(os.path.join(folder, 'scratch', 'art.png'), 'wb') as fh:
                    fh.write(b'x')
                self.assertEqual(sandbox.verify(folder, repo.root, pin=False), ['scratch/art.png: an art file in the sandbox'])
                sandbox._unlock(repo.root)

    @unittest.skipUnless(HAVE_GIT, 'needs git')
    def test_pins(self):
        with tempfile.TemporaryDirectory() as d:
            g = ['git', '-C', d, '-c', 'user.name=t', '-c', 'user.email=t@t']
            subprocess.run(g + ['init', '-q'], check=True)
            p = os.path.join(d, 'doc.md')
            with open(p, 'w') as fh:
                fh.write('one\n')
            subprocess.run(g + ['add', 'doc.md'], check=True)
            subprocess.run(g + ['commit', '-qm', 'x'], check=True)
            self.assertEqual(sandbox.committed_blob(p), sandbox.git_blob(p))
            with open(p, 'w') as fh:
                fh.write('two\n')
            self.assertNotEqual(sandbox.committed_blob(p), sandbox.git_blob(p))
            self.assertIsNone(sandbox.committed_blob(os.path.join(tempfile.gettempdir(), 'nope.md')))


class AgentOutTests(Sandbox):
    def test_copies_with_no_check(self):
        """No software check decides on a drawing (2026-12-19): agent-out takes it once the sandbox is clean."""
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(PX_DRAWING)
        with open(self.path('out', 'labels.json'), 'w') as fh:
            json.dump({'units': 'px', 'labels': [{'id': 'sq', 'type': 'place', 'anchor': {'map': [640, 240]},
                                   'label': {'text': 'Square'}, 'note': 'brief'}]}, fh)
        self.assertEqual(sandbox.take_out(self.b, self.repo.root), ['drawing.svg'])
        with open(os.path.join(self.b.zone, 'drawing.svg')) as fh:
            self.assertEqual(fh.read(), PX_DRAWING)
        self.assertIn('sandbox clean', notes.status(self.b, 'cartographer')['history'][-1]['what'])

    def test_a_drawing_is_taken_as_it_is(self):
        """The half street, which drawcheck refused for its coverage, goes to zones/ as drawn: the reviewer judges
        it."""
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(HALF)
        self.assertEqual(sandbox.take_out(self.b, self.repo.root), ['drawing.svg'])
        with open(os.path.join(self.b.zone, 'drawing.svg')) as fh:
            self.assertEqual(fh.read(), HALF)
        self.assertIsNone(review.open_failure(self.b, 'cartographer'))

    def test_a_leak_is_never_taken(self):
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(PX_DRAWING)
        with open(self.path('stray.md'), 'w') as fh:
            fh.write('x\n')
        with self.assertRaises(SystemExit) as e:
            sandbox.take_out(self.b, self.repo.root)
        self.assertIn('fails L11', str(e.exception))
        self.assertFalse(os.path.exists(os.path.join(self.b.zone, 'drawing.svg')))

    def test_the_handoff_is_checked(self):
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(PX_DRAWING)
        for bad, want in (({'id': 'x'}, 'want a list'), ([{'id': 'x', 'text': 'as the art shows'}], '"art"'),
                          ([{'id': 'x', 'text': 'a wall', 'applies_to': [0, 0, 10, 10]}], 'must be an object'),
                          ([{'id': 'x', 'text': 'a wall', 'applies_to': {'box': 'H-8'}}], 'four numbers')):
            with open(self.path('out', 'handoff.json'), 'w') as fh:
                json.dump(bad, fh)
            with self.assertRaises(SystemExit) as e:
                sandbox.take_out(self.b, self.repo.root)
            self.assertIn(want, str(e.exception))
        self.assertFalse(os.path.exists(os.path.join(self.b.zone, 'drawing.svg')))
        with open(self.path('out', 'handoff.json'), 'w') as fh:
            json.dump([{'id': 'x', 'text': 'the wall Spalose asked for', 'by': 'Spalose'}], fh)   # an editor's name is no leak
        self.assertEqual(sandbox.take_out(self.b, self.repo.root), ['drawing.svg'])
        with open(self.path('out', 'handoff.json'), 'w') as fh:
            json.dump([{'id': f'm{i}', 'text': 'a wall', 'meant': v} for i, v in enumerate(('yes', None, 1, False, True))], fh)
        said = io.StringIO()
        with contextlib.redirect_stdout(said):                                      # a slip in the mark refuses nothing
            self.assertEqual(sandbox.take_out(self.b, self.repo.root), ['drawing.svg'])
        self.assertEqual(said.getvalue().count('taken as not meant'), 3)
        self.assertEqual([e.get('meant') for e in N.handoff(self.b, 'cartographer')], [None, None, None, False, True])
        with open(self.path('out', 'handoff.json'), 'w') as fh:
            json.dump([{'id': 'x', 'text': 'a wall', 'for': 'artist'}], fh)
        with self.assertRaises(SystemExit) as e:
            sandbox.take_out(self.b, self.repo.root)
        self.assertIn('for must name one or more of surveyor, cartographer', str(e.exception))
        with open(self.path('out', 'handoff.json'), 'w') as fh:
            fh.write('[{')
        with self.assertRaises(SystemExit) as e:
            sandbox.take_out(self.b, self.repo.root)
        self.assertIn('handoff.json: does not parse', str(e.exception))

    def test_a_rerun_keeps_the_attempt(self):
        """A rerun after a failed step refreshes the sandbox: out/ keeps the attempt and its report."""
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(HALF)
        with open(self.path('out', 'report.md'), 'w') as fh:
            fh.write('# notes\nthe east room is a guess\n')
        folder = sandbox.build(self.b, self.repo.root, pin=False)
        with open(os.path.join(folder, 'out', 'drawing.svg')) as fh:
            self.assertEqual(fh.read(), HALF)
        self.assertEqual(sorted(os.listdir(os.path.join(folder, 'out'))), ['drawing.svg', 'report.md'])
        self.assertEqual(sandbox.verify(folder, self.repo.root, pin=False), [])


def extracted(b, y=100):
    """The surveyor's replay in the cache's extract/: one layer, and walls.svg with one line at y px."""
    from tools.mapgen.geolines import clean, walls
    ex = b.extract
    os.makedirs(ex, exist_ok=True)
    h = TC.street(lambda x, yy: np.where(x < 120, 0.0, 6.0))
    imgio.write_height(ex, 'heightmap.ground', h, {'layer': 'ground', 'range': {'floor': [0.0, 6.0]}})
    imgio.write_image(ex, 'texturemap.ground', np.zeros((TC.SIZE, TC.SIZE, 3), np.uint8), {'layer': 'ground'})
    atomic_write(os.path.join(ex, 'walls.svg'), walls.svg([('ground', [clean.Line([(100, y, 0.0), (900, y, 0.0)])])]))


class HandedTests(Sandbox):
    """Tooling plan C.3, C.5: a role's answers, handoff and notes at agent-out, and what a new sandbox starts with."""
    def setUp(self):
        super().setUp()
        from tools.mapgen import findings as F, notes as N
        self.F, self.N = F, N
        doc = F.new(self.b.map)
        new = {'role': 'cartographer', 'cell': 'H-9', 'severity': 'medium', 'category': 'missing'}
        F.merge_delta(doc, {'new': [{**new, 'text': 'One.'}, {**new, 'text': 'Two.'},
                                    {**new, 'role': 'decorator', 'text': 'Three.'}]}, 1, 1)
        F.person(doc, 'F001', 'Spalose', 'The west wall.')
        F.save(self.b, doc)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.put('out/drawing.svg', PX_DRAWING)

    def put(self, rel, text):
        with open(self.path(*rel.split('/')), 'w') as fh:
            fh.write(text if isinstance(text, str) else json.dumps(text))

    def history(self, fid):
        return [(h['by'], h.get('reply'), h['text']) for h in self.F.find(self.F.load(self.b), fid)['history']]

    def start(self):
        with open(self.path('START.md')) as fh:
            return fh.read()

    def test_the_findings_are_placed_with_their_history(self):
        """Read-only, and whoever signs an entry is no leak."""
        with open(self.path('findings.json')) as fh:
            self.assertEqual(json.load(fh)['findings'][0]['history'][1]['by'], 'Spalose')
        self.assertFalse(os.access(self.path('findings.json'), os.W_OK))
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])
        self.assertIn('is in findings.json. Answer each in out/replies.json', self.start())
        doc = self.F.load(self.b)
        doc['findings'][0]['history'][1]['text'] = 'as the art shows'
        self.F.save(self.b, doc)
        with self.assertRaises(SystemExit) as e:
            sandbox.build(self.b, self.repo.root, pin=False)
        self.assertIn('findings.json: findings[0].history[1].text: "art"', str(e.exception))

    def test_answers_go_into_the_history_once(self):
        self.put('out/replies.json', [{'id': 'F001', 'reply': 'fixed', 'text': 'drew it', 'changed': ['wall-1']},
                                      {'id': 'F009', 'reply': 'fixed', 'text': 'x'}])
        sandbox.take_out(self.b, self.repo.root)
        self.assertEqual(self.history('F001')[-1], ('cartographer', 'fixed', 'drew it'))
        doc = self.F.load(self.b)
        self.assertEqual(doc['findings'][0]['status'], 'open')                      # a claim closes nothing
        self.assertEqual(self.F.replies_since(doc), ['F001'])
        self.assertTrue(os.path.exists(self.path('out', 'replies.json')))
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertFalse(os.path.exists(self.path('out', 'replies.json')))
        self.assertTrue(os.path.exists(self.path('previous', 'r1', 'out', 'replies.json')))
        self.assertIn("About your last replies:\n- reply 2: no finding 'F009'; skipped\n- no reply from the cartographer "
                      'to F002', self.start())
        self.assertIn('Inputs changed since your last round: brief.md', self.start())  # findings.json is the message's own
        sandbox.take_out(self.b, self.repo.root)
        self.assertEqual(len(self.history('F001')), 3)                              # not taken twice

    def test_answers_that_do_not_parse_are_refused(self):
        self.put('out/replies.json', '[{"id": ')
        with self.assertRaises(SystemExit) as e:
            sandbox.take_out(self.b, self.repo.root)
        self.assertIn('replies.json: does not parse, nothing copied', str(e.exception))
        self.assertFalse(os.path.exists(os.path.join(self.b.zone, 'drawing.svg')))

    def test_answers_of_a_refused_run_stay(self):
        """Only what agent-out took moves aside at the next refresh."""
        self.put('out/replies.json', [{'id': 'F001', 'reply': 'fixed', 'text': 'x'}])
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertTrue(os.path.exists(self.path('out', 'replies.json')))

    def second_run(self):
        sandbox._unlock(self.b.root)
        osys.rmtree(self.b.root)
        sandbox.build(self.b, self.repo.root, pin=False)

    def handed_on(self):
        return [(x['id'], x['text']) for x in self.N.status(self.b, 'cartographer')['handoff']]

    def test_saying_nothing_about_handoffs_takes_none_back(self):
        """Rounds of a second run, by what the role leaves in out/handoff.json; None: the file stays as it was. Answers
        alone say nothing about the handoff."""
        well, dry = {'id': 'well', 'text': 'a well'}, {'id': 'dry', 'text': 'a dry well'}
        for rounds in ([(None, ['nook']), ([well], ['well']), (None, ['well']), ([well, dry], ['well', 'dry'])],
                       [([], []), (None, []), ([dry], ['dry'])]):
            self.put('out/handoff.json', [{'id': 'nook', 'text': 'a nook'}])
            sandbox.take_out(self.b, self.repo.root)
            self.second_run()
            for i, (hand, want) in enumerate(rounds):
                self.put('out/replies.json', [{'id': 'F001', 'reply': 'fixed', 'text': f'moved it {i}'}])
                if hand is not None:
                    self.put('out/handoff.json', hand)
                for _ in range(2):                                                  # agent-out may run twice
                    sandbox.take_out(self.b, self.repo.root)
                    self.assertEqual([i for i, _ in self.handed_on()], want, rounds)
                sandbox.build(self.b, self.repo.root, pin=False)

    def test_a_findings_file_in_out_is_no_answer(self):
        """Roles wrote out/findings.json before 2026-12-19; mg does not read it now."""
        self.put('out/findings.json', [{'id': 'F002', 'text': 'moved it'}, {'id': 'nook', 'text': 'a nook'}])
        sandbox.take_out(self.b, self.repo.root)
        self.assertFalse([h for h in self.history('F002') if h[0] == 'cartographer'])
        self.assertFalse(self.N.status(self.b, 'cartographer').get('handoff'))

    def test_the_seeded_file_put_back_as_it_was_counts(self):
        """Only the newest bytes seeded or taken say nothing."""
        self.put('out/handoff.json', [{'id': 'nook', 'text': 'a nook'}])
        sandbox.take_out(self.b, self.repo.root)
        self.second_run()
        with open(self.path('out', 'handoff.json')) as fh:
            seeded = fh.read()
        for text, want in ((json.dumps(json.loads(seeded) + [{'id': 'well', 'text': 'a well'}]), ['nook', 'well']),
                           (seeded, ['nook']), ('[]', []), (seeded, ['nook'])):
            self.put('out/handoff.json', text)
            sandbox.take_out(self.b, self.repo.root)
            self.assertEqual([i for i, _ in self.handed_on()], want)
            sandbox.build(self.b, self.repo.root, pin=False)

    def test_what_a_stopped_agent_out_did_not_save_is_still_new(self):
        """agent-out stops before the answers or the handoff are saved, and the sandbox is refreshed."""
        from tools.mapgen import findings as F
        for i, (where, what) in enumerate(((F, 'save'), (self.N, 'record_run'))):
            with self.subTest(what):
                text = f'did {i}'
                self.put('out/handoff.json', [{'id': 'nook', 'text': text}])
                self.put('out/replies.json', [{'id': 'F001', 'reply': 'fixed', 'text': text}])
                with mock.patch.object(where, what, side_effect=OSError('disk full')), self.assertRaises(OSError):
                    sandbox.take_out(self.b, self.repo.root)
                sandbox.build(self.b, self.repo.root, pin=False)
                sandbox.take_out(self.b, self.repo.root)
                self.assertEqual(self.handed_on(), [('nook', text)])
                self.assertEqual([h[2] for h in self.history('F001')].count(text), 1)
                sandbox.build(self.b, self.repo.root, pin=False)

    def test_a_handoff_of_before_the_first_review_is_not_added_again(self):
        os.remove(os.path.join(self.b.zone, 'findings.json'))
        self.put('out/handoff.json', [{'id': 'nook', 'text': 'a nook'}])
        sandbox.take_out(self.b, self.repo.root)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.put('out/handoff.json', [{'id': 'well', 'text': 'a well'}])
        sandbox.take_out(self.b, self.repo.root)
        self.assertEqual(self.handed_on(), [('well', 'a well')])

    def next_review(self):
        doc = self.F.load(self.b)
        self.F.merge_delta(doc, {'changes': [{'id': 'F001', 'status': 'open', 'why': 'still there'}]}, 1,
                           self.F.latest(doc)[1] + 1)
        self.F.save(self.b, doc)

    def test_the_same_answers_again_are_not_moved_aside_unread(self):
        same = [{'id': 'F001', 'reply': 'fixed', 'text': 'drew it'}]
        self.put('out/replies.json', same)
        sandbox.take_out(self.b, self.repo.root)
        self.next_review()
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertFalse(os.path.exists(self.path('out', 'replies.json')))
        self.put('out/replies.json', same)                                          # and this attempt is refused
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertTrue(os.path.exists(self.path('out', 'replies.json')))
        sandbox.take_out(self.b, self.repo.root)
        self.assertEqual(self.history('F001').count(('cartographer', 'fixed', 'drew it')), 2)

    def test_notes_are_checked_in_and_a_new_run_starts_with_them(self):
        self.put('out/report.md', 'line one\nas the art shows\n')
        self.put('out/handoff.json', [{'id': 'nook', 'for': 'decorator', 'text': 'a nook at (400, 200)',
                                       'applies_to': {'box': [400, 160, 480, 400]}}])
        sandbox.take_out(self.b, self.repo.root)
        with open(os.path.join(self.b.zone, 'reports', 'cartographer.md')) as fh:
            self.assertEqual(fh.read(), 'line one\nas the [...] shows\n')
        sandbox._unlock(self.b.root)
        osys.rmtree(self.b.root)
        sandbox.build(self.b, self.repo.root, pin=False)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertEqual(os.listdir(self.path('scratch')), [])                    # no old script
        with open(self.path('out', 'report.md')) as fh:
            self.assertEqual(fh.read(), 'line one\nas the [...] shows\n')
        self.assertTrue(os.access(self.path('out', 'report.md'), os.W_OK))
        with open(self.path('out', 'handoff.json')) as fh:
            self.assertEqual(json.load(fh), [{'id': 'nook', 'for': ['decorator'], 'text': 'a nook at (400, 200)',
                                              'applies_to': {'box': [400, 160, 480, 400]}}])
        self.assertIn('From the map\'s last run, for you to go on from: out/report.md, out/handoff.json.',
                      self.start())                                                # also after a second refresh


class RefreshTests(Sandbox):
    """Tooling plan B.2: after a role's first run agent-in refreshes its sandbox, never removes it."""

    def start(self):
        with open(self.path('START.md')) as fh:
            return fh.read()

    def test_refresh_keeps_the_agents_work(self):
        for rel, text in (('out/drawing.svg', PX_DRAWING), ('out/report.md', 'mine'), ('scratch/x.py', 'print(1)'),
                          ('views/v.txt', 'a view')):
            with open(self.path(*rel.split('/')), 'w') as fh:
                fh.write(text)
        self.assertIn('Round r0 of map', self.start())
        N.add_note(self.b, 'cartographer', {'id': 'gate', 'by': 'Akaden', 'kind': 'note', 'why': 'x',
                                            'text': 'The gate is open.'})
        folder = sandbox.build(self.b, self.repo.root, pin=False)
        self.assertEqual(folder, self.folder)
        for rel, text in (('out/drawing.svg', PX_DRAWING), ('out/report.md', 'mine'), ('scratch/x.py', 'print(1)'),
                          ('views/v.txt', 'a view')):
            with open(self.path(*rel.split('/'))) as fh:
                self.assertEqual(fh.read(), text, rel)
        self.assertIn('gate', open(self.path('cartographer.feedback.json')).read())
        self.assertTrue(os.path.exists(self.path('previous', 'r0', 'brief.md')))          # the brief names the note
        self.assertTrue(os.access(self.path('previous', 'r0', 'brief.md'), os.W_OK))
        start = self.start()
        self.assertIn('Round r1 of map', start)
        self.assertIn('cartographer.feedback.json', start)
        self.assertIn('Feedback changed since your last round: cartographer:gate.', start)
        self.assertEqual(sandbox.verify(folder, self.repo.root, pin=False), [])
        sandbox.build(self.b, self.repo.root, pin=False)       # again before the agent started: it still has to hear
        self.assertRegex(self.start(), r'Inputs changed since your last round: [^\n]*brief\.md')
        self.assertIn('Feedback changed since your last round: cartographer:gate.', self.start())
        self.assertTrue(os.path.exists(self.path('previous', 'brief.md')))
        session.update_run(self.b, 'cartographer', end='then')
        sandbox.build(self.b, self.repo.root, pin=False)                       # its run ended, and nothing changed
        self.assertIn('Inputs changed since your last round: none.', self.start())
        self.assertFalse(os.path.exists(self.path('previous', 'brief.md')))   # an older change is not "the last"
        self.assertTrue(os.path.exists(self.path('previous', 'r0', 'brief.md')))
        runs = session.runs(self.b, 'cartographer')
        self.assertEqual([r['round'] for r in runs], [0, 1, 2, 3])
        session.update_run(self.b, 'cartographer', end='then')
        p = N.notes_path(self.b, 'cartographer')                               # an editor removes the remark
        with open(p) as fh:
            doc = json.load(fh)
        sandbox._unlock(p) if not os.access(p, os.W_OK) else None
        with open(p, 'w') as fh:
            json.dump({**doc, 'remarks': []}, fh)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertIn('Remarks removed since your last round: cartographer:gate. They no longer hold', self.start())

    def test_peoples_edits_win(self):
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(PX_DRAWING)
        sandbox.take_out(self.b, self.repo.root)
        sandbox.build(self.b, self.repo.root, pin=False)                       # nobody touched zones/
        with open(self.path('out', 'drawing.svg')) as fh:
            self.assertEqual(fh.read(), PX_DRAWING)
        self.assertNotIn('an editor changed', self.start())
        edited = PX_DRAWING.replace('L880,480 L80,480 L80,320', 'L880,480 L80,480')
        z = os.path.join(self.b.zone, 'drawing.svg')
        os.chmod(z, 0o644)
        with open(z, 'w') as fh:
            fh.write(edited)
        sandbox.build(self.b, self.repo.root, pin=False)
        with open(self.path('out', 'drawing.svg')) as fh:
            self.assertNotIn('L80,320', fh.read())
        with open(self.path('previous', 'r1', 'out', 'drawing.svg')) as fh:
            self.assertIn('L80,320', fh.read())
        self.assertIn('drawing.svg (an editor changed it in zones/', self.start())
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def edit(self, old, new):
        """An editor changes the drawing in zones/."""
        z = os.path.join(self.b.zone, 'drawing.svg')
        text = PX_DRAWING
        if os.path.exists(z):
            with open(z) as fh:
                text = fh.read()
            os.remove(z)
        self.assertIn(old, text)
        with open(z, 'w') as fh:
            fh.write(text.replace(old, new))

    def out(self, text=None, name='drawing.svg'):
        if text is not None:
            with open(self.path('out', name), 'w') as fh:
                fh.write(text)
        with open(self.path('out', name)) as fh:
            return fh.read()

    def test_the_wrappers_run_from_the_sandbox_after_a_refresh(self):
        """Review of #58, 1: a refresh fills a staging folder, but xi and mg name the sandbox itself."""
        for name, run in (('mgpy', f'exec "{sh_path(sys.executable)}" "$@"'), ('mg', 'echo "$REMAPSTER_SANDBOX" "$@"')):
            script(os.path.join(self.repo.root, name), run)                # the repository's, without uv
        for _ in range(2):
            sandbox.build(self.b, self.repo.root, pin=False)
            for name in ('mg', 'mgpy', 'xi'):
                with open(self.path(name)) as fh:
                    self.assertNotIn('.refresh-', fh.read())
            r = subprocess.run([*SH, self.path('xi'), 'types'], capture_output=True, text=True, cwd=tempfile.gettempdir())
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn('height', r.stdout)
            r = subprocess.run([*SH, self.path('mg'), 'view'], capture_output=True, text=True, cwd=tempfile.gettempdir())
            self.assertEqual(r.stdout.split(), [sh_path(os.path.abspath(self.folder)), 'view'])

    def test_a_persons_edit_is_applied_once(self):
        """Review of #58, 3: the second refresh leaves the work the agent did on top of the edit."""
        self.out(PX_DRAWING)
        sandbox.take_out(self.b, self.repo.root)
        self.edit('L880,480 L80,480 L80,320', 'L880,480 L80,480')
        sandbox.build(self.b, self.repo.root, pin=False)
        later = self.out().replace('L880,480 L80,480', 'L870,480 L80,480')
        self.assertNotEqual(later, self.out())
        self.out(later)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertEqual(self.out(), later)
        self.assertNotIn('an editor changed', self.start())
        self.edit('L880,480 L80,480', 'L860,480 L80,480')                      # a new edit is applied
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertIn('L860,480', self.out())
        with open(self.path('previous', 'r2', 'out', 'drawing.svg')) as fh:
            self.assertEqual(fh.read(), later)
        sandbox.take_out(self.b, self.repo.root)                               # nobody changed it since

    def test_a_refused_refresh_keeps_the_change_list(self):
        """Review of #58, 4: the run is recorded once verify passes, so the retry reports the same changes."""
        extracted(self.b, 100)
        sandbox.build(self.b, self.repo.root, pin=False)
        session.update_run(self.b, 'cartographer', end='then')
        with open(self.path('walls.svg')) as fh:
            seen = fh.read()
        mine = PX_DRAWING.replace('L880,480 L80,480', 'L870,480 L80,480')
        self.out(mine)
        extracted(self.b, 140)
        self.edit('L880,480 L80,480 L80,320', 'L880,480 L80,480')
        with open(self.path('stray.txt'), 'w') as fh:
            fh.write('x')
        for y in (140, 160):                                                   # refused twice, the inputs moving on
            extracted(self.b, y)
            with self.assertRaises(SystemExit) as e:
                sandbox.build(self.b, self.repo.root, pin=False)
            self.assertIn('stray.txt', str(e.exception))
            self.assertEqual(len(session.runs(self.b, 'cartographer')), 2)
        os.remove(self.path('stray.txt'))
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertIn('Round r2 of map', self.start())
        self.assertRegex(self.start(), r'Inputs changed since your last round: [^\n]*walls\.svg')
        self.assertIn('drawing.svg (an editor changed it', self.start())
        for rel in (('previous', 'walls.svg'), ('previous', 'r1', 'walls.svg')):
            with open(self.path(*rel)) as fh:
                self.assertEqual(fh.read(), seen)                              # what the last run saw
        with open(self.path('previous', 'r1', 'out', 'drawing.svg')) as fh:
            self.assertEqual(fh.read(), mine)
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_a_sandbox_without_a_record_takes_zones(self):
        """Review of #58, 5: a sandbox from before run.json: zones/ wins over its old out/, which is kept."""
        self.out(PX_DRAWING)
        sandbox.take_out(self.b, self.repo.root)
        os.remove(session.path(self.b))
        mine = PX_DRAWING.replace('L880,480 L80,480', 'L870,480 L80,480')
        self.edit('L880,480 L80,480 L80,320', 'L880,480 L80,480')
        self.out(mine)
        with self.assertRaises(SystemExit) as e:                               # agent-out cannot tell whose is newer
            sandbox.take_out(self.b, self.repo.root)
        self.assertIn('nothing copied', str(e.exception))
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertNotIn('L80,320', self.out())
        with open(self.path('previous', 'before', 'out', 'drawing.svg')) as fh:
            self.assertEqual(fh.read(), mine)
        self.assertIn('zones/ differs from your out/', self.start())
        self.assertIn('previous/before/out/drawing.svg', self.start())
        with open(os.path.join(self.b.zone, 'drawing.svg')) as fh:
            self.assertNotIn('L80,320', fh.read())
        sandbox.take_out(self.b, self.repo.root)

    def test_an_edit_while_the_agent_works_stops_agent_out(self):
        """The editors' edits win: agent-out copies nothing over one, names both files, and a refresh brings it in."""
        sandbox.build(self.b, self.repo.root, pin=False)
        mine = PX_DRAWING.replace('L880,480 L80,480', 'L870,480 L80,480')
        self.out(mine)
        self.edit('L880,480 L80,480 L80,320', 'L880,480 L80,480')
        z = os.path.join(self.b.zone, 'drawing.svg')
        with open(z) as fh:
            theirs = fh.read()
        kept = self.path('previous', 'r1', 'out', 'drawing.svg')
        with self.assertRaises(SystemExit) as e:
            sandbox.take_out(self.b, self.repo.root)
        for want in (z, kept, 'mapgen agent-in 900/0 --role cartographer'):
            self.assertIn(want.replace(os.sep, '/'), str(e.exception).replace(os.sep, '/'))
        with open(z) as fh:
            self.assertEqual(fh.read(), theirs)
        with open(kept) as fh:
            self.assertEqual(fh.read(), mine)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertNotIn('L80,320', self.out())
        self.assertIn('drawing.svg (an editor changed it', self.start())
        self.assertIn('yours is previous/r1/out/drawing.svg', self.start())
        self.assertEqual(sandbox.take_out(self.b, self.repo.root), ['drawing.svg'])

    def test_work_in_a_placed_file_is_saved(self):
        """Second review of #58, 1: the agent changed the placed drawing.svg; the refresh keeps it and says where."""
        self.out(PX_DRAWING)
        sandbox.take_out(self.b, self.repo.root)
        sandbox.build(self.b, self.repo.root, pin=False)
        mine = PX_DRAWING.replace('L880,480 L80,480', 'L870,480 L80,480')
        os.chmod(self.path('drawing.svg'), 0o644)
        with open(self.path('drawing.svg'), 'w') as fh:
            fh.write(mine)
        with self.assertRaises(SystemExit):
            sandbox.take_out(self.b, self.repo.root)
        with open(self.path('stray.txt'), 'w') as fh:                          # a refused refresh in between
            fh.write('x')
        with self.assertRaises(SystemExit):
            sandbox.build(self.b, self.repo.root, pin=False)
        os.remove(self.path('stray.txt'))
        for _ in range(2):                                                     # and one refresh more than needed
            sandbox.build(self.b, self.repo.root, pin=False)
            with open(self.path('previous', 'r1', 'yours', 'drawing.svg')) as fh:
                self.assertEqual(fh.read(), mine)
            self.assertIn('drawing.svg in previous/r1/yours/drawing.svg', self.start())
            self.assertIn('previous/r1/yours/drawing.svg', session.message(self.b, 'cartographer', self.folder))
        yours = [n for d, _, f in os.walk(self.path('previous')) if 'yours' in d for n in f]
        self.assertEqual(yours, ['drawing.svg'])                               # mg's own files are not taken for it
        sandbox.take_out(self.b, self.repo.root)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertNotIn('yours', self.start())

    def test_a_second_edit_after_a_refused_refresh_names_the_agents_version(self):
        self.out(PX_DRAWING)
        sandbox.take_out(self.b, self.repo.root)
        mine = PX_DRAWING.replace('L880,480 L80,480', 'L870,480 L80,480')
        self.out(mine)
        self.edit('L880,480 L80,480 L80,320', 'L880,480 L80,480')
        with open(self.path('stray.txt'), 'w') as fh:
            fh.write('x')
        with self.assertRaises(SystemExit):
            sandbox.build(self.b, self.repo.root, pin=False)
        os.remove(self.path('stray.txt'))
        self.edit('L880,480 L80,480', 'L860,480 L80,480')
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertIn('L860,480', self.out())
        self.assertIn('yours is previous/r0/out/drawing.svg)', self.start())
        with open(self.path('previous', 'r0', 'out', 'drawing.svg')) as fh:
            self.assertEqual(fh.read(), mine)
        self.assertEqual(os.listdir(self.path('previous', 'r0', 'out')), ['drawing.svg'])

    # ---- the third review of #58: a refused refresh changes nothing, and nothing of the agent's is lost

    def all_files(self):
        got = {}
        for d, _, files in os.walk(self.folder):
            for n in files:
                p = os.path.join(d, n)
                got[os.path.relpath(p, self.folder)] = (sandbox.sha(p), os.stat(p).st_mode)
        return got

    def set_zones(self, text):
        z = os.path.join(self.b.zone, 'drawing.svg')
        if os.path.exists(z):
            os.remove(z)
        if text is not None:
            with open(z, 'w') as fh:
                fh.write(text)

    def test_an_edit_taken_back_after_a_refused_refresh(self):
        """The edit (or the deletion) never reached out/, so taking it back leaves the agent's unfinished work."""
        self.out(PX_DRAWING)
        sandbox.take_out(self.b, self.repo.root)
        sandbox.build(self.b, self.repo.root, pin=False)
        with open(os.path.join(self.b.zone, 'drawing.svg')) as fh:
            was = fh.read()
        mine = PX_DRAWING.replace('L880,480 L80,480', 'L870,480 L80,480')
        self.out(mine)
        before = self.all_files()
        for edit in (was.replace('<g', '<!-- as in the art --><g', 1), None):
            with self.subTest(edit=bool(edit)):
                self.set_zones(edit)
                if edit is None:
                    with open(self.path('stray.txt'), 'w') as fh:
                        fh.write('x')
                with self.assertRaises(SystemExit) as e:
                    sandbox.build(self.b, self.repo.root, pin=False)
                self.assertIn('fails L11', str(e.exception))
                if edit is None:
                    os.remove(self.path('stray.txt'))
                self.assertEqual(self.all_files(), before)
                self.assertEqual([n for n in os.listdir(self.b.root) if n.startswith('.refresh')], [])
                self.set_zones(was)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertEqual(self.out(), mine)
        self.assertIn('Inputs changed since your last round: none.', self.start())
        sandbox.take_out(self.b, self.repo.root)
        with open(os.path.join(self.b.zone, 'drawing.svg')) as fh:
            self.assertEqual(fh.read(), mine)

    def test_an_edit_taken_back_after_a_stopped_refresh(self):
        """Killed after out/ was changed and before the run was recorded: the same."""
        self.out(PX_DRAWING)
        sandbox.take_out(self.b, self.repo.root)
        sandbox.build(self.b, self.repo.root, pin=False)
        mine = PX_DRAWING.replace('L880,480 L80,480', 'L870,480 L80,480')
        self.out(mine)
        first = PX_DRAWING.replace('L880,480 L80,480', 'L860,480 L80,480')
        for edit in (first, None):
            with self.subTest(edit=bool(edit)):
                self.set_zones(edit)
                with mock.patch('tools.mapgen.session.start_run', side_effect=KeyboardInterrupt):
                    with self.assertRaises(KeyboardInterrupt):
                        sandbox.build(self.b, self.repo.root, pin=False)
                self.assertNotEqual(self.out() if edit else None, mine)
                self.set_zones(PX_DRAWING)
                sandbox.build(self.b, self.repo.root, pin=False)
                self.assertEqual(self.out(), mine)
                self.assertNotIn('a person', self.start())
        self.set_zones(first)                                                  # applied, then another, taken back
        sandbox.build(self.b, self.repo.root, pin=False)
        self.set_zones(PX_DRAWING)
        with mock.patch('tools.mapgen.session.start_run', side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                sandbox.build(self.b, self.repo.root, pin=False)
        self.set_zones(first)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertEqual(self.out(), first)
        self.set_zones(PX_DRAWING)                                             # stopped once the run is recorded
        with mock.patch('tools.mapgen.session.save_manifest', side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                sandbox.build(self.b, self.repo.root, pin=False)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertEqual(self.out(), PX_DRAWING)

    def test_stopped_before_a_deleted_output_is_removed(self):
        """Killed between noting the deletion and removing out/'s file: the next refresh removes it."""
        self.out(PX_DRAWING)
        sandbox.take_out(self.b, self.repo.root)
        sandbox.build(self.b, self.repo.root, pin=False)
        mine = PX_DRAWING.replace('L880,480 L80,480', 'L870,480 L80,480')
        self.out(mine)
        self.set_zones(None)
        out, real = self.path('out', 'drawing.svg'), osys.remove

        def die(p, *a, **kw):
            if p == out:
                raise KeyboardInterrupt
            return real(p, *a, **kw)
        with mock.patch('tools.mapgen.sandbox.osys.remove', side_effect=die), self.assertRaises(KeyboardInterrupt):
            sandbox.build(self.b, self.repo.root, pin=False)
        self.assertTrue(os.path.exists(out))
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertFalse(os.path.exists(out))
        self.assertIn('yours is previous/r1/out/drawing.svg', self.start())
        with open(self.path('previous', 'r1', 'out', 'drawing.svg')) as fh:
            self.assertEqual(fh.read(), mine)
        self.out(mine)                                                         # drawn again on purpose, then a refresh
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertEqual(self.out(), mine)

    def test_a_file_mg_was_writing_when_it_was_stopped(self):
        for name in ('START.md.tmp4711', 'MANIFEST.txt.tmp4711'):
            with open(self.path(name), 'w') as fh:
                fh.write('half')
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertFalse([n for n in os.listdir(self.folder) if '.tmp' in n])

    def test_a_sandbox_without_its_manifest_is_not_wiped(self):
        self.out(PX_DRAWING)
        osys.remove(self.path('MANIFEST.txt'))
        before = self.all_files()
        with self.assertRaises(SystemExit) as e:
            sandbox.build(self.b, self.repo.root, pin=False)
        self.assertIn('the sandbox has no MANIFEST.txt', str(e.exception))
        self.assertIn('--force', str(e.exception))
        self.assertEqual(self.all_files(), before)
        had = os.path.join(self.b.root, 'sessions', 'cartographer-r0.manifest')
        self.assertIn(had, str(e.exception))
        shutil.copyfile(had, self.path('MANIFEST.txt'))                        # as the message says
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertEqual(self.out(), PX_DRAWING)
        os.remove(session.path(self.b))                                        # no runs, but work in out/
        osys.remove(self.path('MANIFEST.txt'))
        with self.assertRaises(SystemExit):
            sandbox.build(self.b, self.repo.root, pin=False)
        sandbox.build(self.b, self.repo.root, pin=False, force=True)
        self.assertNotEqual(self.out(), PX_DRAWING)

    def test_a_first_run_stopped_halfway_leaves_no_sandbox(self):
        with mock.patch('tools.mapgen.sandbox._seed_out', side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                sandbox.build(self.b, self.repo.root, pin=False, role='surveyor')
        self.assertFalse(os.path.exists(sandbox.folder_of(self.b, 'surveyor')))
        sandbox.build(self.b, self.repo.root, pin=False, role='surveyor')

    def test_a_file_the_agent_put_where_one_is_placed_now(self):
        """An unlisted trim.json at the root, and then an editor adds one in zones/: the agent's is kept."""
        folder = sandbox.build(self.b, self.repo.root, pin=False, role='surveyor')
        with open(os.path.join(folder, 'trim.json'), 'w') as fh:
            fh.write('{"mine": 1}')
        with open(os.path.join(self.b.zone, 'trim.json'), 'w') as fh:
            fh.write('{"format": "remapster-trim/2", "trims": []}')
        sandbox.build(self.b, self.repo.root, pin=False, role='surveyor')
        with open(os.path.join(folder, 'previous', 'r0', 'yours', 'trim.json')) as fh:
            self.assertEqual(fh.read(), '{"mine": 1}')
        with open(os.path.join(folder, 'START.md')) as fh:
            self.assertIn('trim.json in previous/r0/yours/trim.json', fh.read())

    def test_work_in_the_old_copies_is_kept(self):
        extracted(self.b, 100)
        sandbox.build(self.b, self.repo.root, pin=False)
        session.update_run(self.b, 'cartographer', end='then')
        extracted(self.b, 140)
        sandbox.build(self.b, self.repo.root, pin=False)
        with open(self.path('previous', 'walls.svg')) as fh:
            old = fh.read()
        for k, rel in ((2, 'previous/walls.svg'), (3, 'previous/r1/walls.svg')):
            with open(self.path(*rel.split('/')), 'a') as fh:
                fh.write('<!-- mine -->')
            sandbox.build(self.b, self.repo.root, pin=False)
            with open(self.path('previous', f'r{k}', 'yours', *rel.split('/'))) as fh:
                self.assertEqual(fh.read(), old + '<!-- mine -->')
            self.assertIn(f'previous/r{k}/yours/{rel}', self.start())
            with open(self.path(*rel.split('/'))) as fh:
                self.assertEqual(fh.read(), old)                               # put back from the other copy
        session.update_run(self.b, 'cartographer', end='then')
        sandbox.build(self.b, self.repo.root, pin=False)
        session.update_run(self.b, 'cartographer', end='then')
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertNotIn('yours', self.start())

    def test_an_edit_that_does_not_parse_is_named(self):
        self.set_zones('<svg><g></svg>')
        before = self.all_files()
        with self.assertRaises(SystemExit) as e:
            sandbox.build(self.b, self.repo.root, pin=False)
        self.assertIn(os.path.join(self.b.zone, 'drawing.svg') + ': cannot be read: ', str(e.exception))
        self.assertEqual(self.all_files(), before)

    def test_the_rest_of_the_outputs_when_a_person_deleted_the_first(self):
        self.set_zones(PX_DRAWING)
        folder = sandbox.build(self.b, self.repo.root, pin=False, role='decorator')
        sandbox.take_out(self.b, self.repo.root, role='decorator')
        os.remove(os.path.join(self.b.zone, 'decor.svg'))
        sandbox.build(self.b, self.repo.root, pin=False, role='decorator')
        self.assertFalse(os.path.exists(os.path.join(folder, 'out', 'decor.svg')))
        self.assertEqual(sandbox.take_out(self.b, self.repo.root, role='decorator'), ['labels.json'])

    def test_the_first_message_of_a_run_from_before_run_json(self):
        N.add_note(self.b, 'cartographer', {'id': 'gate', 'by': 'Akaden', 'kind': 'note', 'why': 'x',
                                            'text': 'The gate is open.'})
        os.remove(session.path(self.b))
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertIn('Feedback changed since your last round: cartographer:gate.', self.start())

    def test_a_first_run_names_its_notes(self):
        """Not "Feedback changed: none" on a first run that has notes (fixes after the Jeuno runs, 18)."""
        N.add_note(self.b, 'cartographer', {'id': 'gate', 'by': 'Akaden', 'kind': 'note', 'why': 'x',
                                            'text': 'The gate is open.'})
        sandbox._unlock(self.b.root)
        osys.rmtree(self.b.root)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertIn('This is your first round', self.start())
        self.assertIn('Feedback for you, in cartographer.feedback.json: cartographer:gate.', self.start())
        self.assertNotIn('Notes changed', self.start())

    def test_an_output_that_does_not_parse_is_refused(self):
        self.out(PX_DRAWING.replace('</g>', ''))
        with self.assertRaises(SystemExit) as e:
            sandbox.take_out(self.b, self.repo.root)
        self.assertIn('does not parse, nothing copied', str(e.exception))
        self.assertRegex(str(e.exception), r'out/drawing\.svg: .*(mismatch|tag)')
        self.assertFalse(os.path.exists(os.path.join(self.b.zone, 'drawing.svg')))

    def test_stairs_and_door_symbols_are_reported(self):
        """No door symbols (2026-12-19), and stairs only on the decor's `stairs` (2026-12-23). A report, not a refusal (the owner, 2026-12-20): agent-out takes the
        files and names every such shape in the run, for the role's next round and for the reviewer; nothing is
        removed for it and nothing is sent back."""
        self.out(PX_DRAWING.replace('</g>', '<rect id="door-1" data-layer="doors" class="rm-s-wall_built" x="80" '
                                            'y="240" width="8" height="80"/>'
                                            '<path id="flight" data-layer="stairs" class="rm-s-stair" d="M100,250 L100,300"/></g>'))
        self.assertEqual(sandbox.take_out(self.b, self.repo.root), ['drawing.svg'])
        with open(os.path.join(self.b.zone, 'drawing.svg')) as fh:
            self.assertIn('door-1', fh.read())
        said = session.last_run(self.b, 'cartographer')['not_drawn']
        self.assertEqual(len(said), 1)
        self.assertIn('drawing.svg: 2 shapes of door symbols, or of stairs outside', said[0])
        self.assertIn('door-1 (doors)', said[0])
        self.assertIn('flight (stairs)', said[0])
        sandbox.build(self.b, self.repo.root, pin=False)
        text = session.round_text(self.b, 'cartographer')
        self.assertIn('Your last round drew what the map does not draw', text)
        self.assertIn('door-1 (doors)', text)
        self.out(PX_DRAWING)
        self.assertEqual(sandbox.take_out(self.b, self.repo.root), ['drawing.svg'])
        self.assertNotIn('not_drawn', session.last_run(self.b, 'cartographer'))
        folder = sandbox.build(self.b, self.repo.root, pin=False, role='decorator')
        decor = ('<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">\n'
                 '<g id="market-street">\n'
                 '<g id="flight.a" data-layer="stairs"><path class="rm-s-step" d="M100,100 L120,100"/></g>\n'
                 '<use id="door.b" data-layer="doors" href="#rm-door" x="80" y="240"/>\n'
                 '<g id="fountain" data-layer="landmarks"><use href="#rm-door" x="300" y="300"/>'
                 '<path class="rm-s-step" d="M300,320 L320,320"/></g>\n'
                 '<use id="well" data-layer="decorations" href="#rm-well" x="400" y="300"/>\n'
                 '</g>\n</svg>\n')
        with open(os.path.join(folder, 'out', 'decor.svg'), 'w') as fh:
            fh.write(decor)
        self.assertIn('decor.svg', sandbox.take_out(self.b, self.repo.root, role='decorator'))
        said = session.last_run(self.b, 'decorator')['not_drawn']
        self.assertIn('decor.svg: 3 shapes', said[0])
        for want in ('door.b (doors)', 'fountain (a door symbol)', 'fountain (a stair)'):
            self.assertIn(want, said[0])
        self.assertNotIn('well', said[0])
        self.assertNotIn('flight.a', said[0])
        self.assertEqual(session._not_drawn_review(self.b), [f'agent-out took shapes the map does not draw, and '
                                                             f'compose left them out: decorator {said[0]}.'])

    def test_an_output_a_person_deleted_stays_deleted(self):
        self.out(PX_DRAWING)
        sandbox.take_out(self.b, self.repo.root)
        sandbox.build(self.b, self.repo.root, pin=False)
        z = os.path.join(self.b.zone, 'drawing.svg')
        os.remove(z)
        with self.assertRaises(SystemExit) as e:                               # while the agent works
            sandbox.take_out(self.b, self.repo.root)
        self.assertIn('deleted there', str(e.exception))
        for _ in range(2):
            sandbox.build(self.b, self.repo.root, pin=False)
            self.assertFalse(os.path.exists(self.path('out', 'drawing.svg')))
            self.assertIn('an editor deleted it in zones/', self.start())
            self.assertIn('yours is previous/r1/out/drawing.svg', self.start())
        with self.assertRaises(SystemExit):
            sandbox.take_out(self.b, self.repo.root)
        self.assertFalse(os.path.exists(z))
        self.out(PX_DRAWING)                                                   # drawn again on purpose
        self.assertEqual(sandbox.take_out(self.b, self.repo.root), ['drawing.svg'])
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertNotIn('deleted', self.start())

    def test_a_refresh_leaves_the_agents_modes_and_links(self):
        tool = self.path('scratch', 'run.sh')
        with open(tool, 'w') as fh:
            fh.write('#!/bin/sh\n')
        os.chmod(tool, 0o755)
        os.symlink('/usr', self.path('scratch', 'usr'))                        # a folder that is not ours
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertTrue(os.access(tool, os.X_OK))
        self.assertTrue(os.path.islink(self.path('scratch', 'usr')))

    def test_no_file_is_shared(self):
        """No hardlinks: to an original, to another role's sandbox, or between previous/ and previous/r<k>/. But the texture pictures."""
        extracted(self.b, 100)
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(PX_DRAWING)
        sandbox.build(self.b, self.repo.root, pin=False)
        sandbox.build(self.b, self.repo.root, pin=False, role='decorator')
        session.update_run(self.b, 'cartographer', end='then')
        extracted(self.b, 140)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertTrue(os.path.exists(self.path('previous', 'r1', 'walls.svg')))
        for d, _, files in os.walk(self.b.root):
            for name in files:
                if not name.startswith('texturemap.'):
                    self.assertEqual(os.stat(os.path.join(d, name)).st_nlink, 1, os.path.join(d, name))

    def test_the_texture_pictures_are_one_file(self):
        """In the sandboxes of a run, not with the cache's; where the disk does not link they are copies."""
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(PX_DRAWING)
        name = next(n for n in sorted(os.listdir(self.folder)) if n.startswith('texturemap.') and n.endswith('.webp'))
        mine = os.stat(self.path(name))
        self.assertEqual(mine.st_nlink, 1)                                     # no other role has one yet
        with mock.patch('os.link', side_effect=OSError('no links here')):
            other = sandbox.build(self.b, self.repo.root, pin=False, role='decorator')
        self.assertEqual(os.stat(os.path.join(other, name)).st_nlink, 1)
        with mock.patch.object(sandbox, '_share', side_effect=lambda src, *a: False):
            sandbox.build(self.b, self.repo.root, pin=False, role='decorator')
        self.assertEqual(os.stat(os.path.join(other, name)).st_nlink, 1)
        other = sandbox.build(self.b, self.repo.root, pin=False, role='decorator', force=True)
        self.assertTrue(os.path.samefile(os.path.join(other, name), self.path(name)))
        self.assertFalse(os.path.samefile(os.path.join(self.b.cache, name), self.path(name)))
        for role, d in (('cartographer', self.folder), ('decorator', other)):
            sandbox.build(self.b, self.repo.root, pin=False, role=role)           # refreshed: as it was
            self.assertEqual(sandbox.verify(d, self.repo.root, pin=False), [])
            self.assertFalse(os.access(os.path.join(d, name), os.W_OK))
        self.assertTrue(os.path.samefile(os.path.join(other, name), self.path(name)))
        def read(p):
            with open(p, 'rb') as fh:
                return fh.read()
        was = read(self.path('texturemap.L0.webp'))
        imgio.write_image(self.b.cache, 'texturemap.L0', np.full((TC.SIZE, TC.SIZE, 3), 90, np.uint8), {'level': 0})
        changed = 'texturemap.L0.webp'
        sandbox.build(self.b, self.repo.root, pin=False)                       # a new one here leaves the other role's alone
        self.assertFalse(os.path.samefile(os.path.join(other, changed), self.path(changed)))
        self.assertEqual(read(os.path.join(other, changed)), was)
        self.assertNotEqual(read(self.path(changed)), was)
        sandbox._remove(self.folder)
        self.assertEqual(read(os.path.join(other, changed)), was)

    def test_old_check_files_are_cleared(self):
        for name in ('drawcheck.json', 'drawcheck.log', 'preview.log'):
            with open(self.path(name), 'w') as fh:
                fh.write('{}')
        self.assertTrue(any('not placed by agent-in' in p for p in sandbox.verify(self.folder, self.repo.root,
                                                                                pin=False)))
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertFalse(os.path.exists(self.path('drawcheck.json')))
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_the_agents_floor_export_passes(self):
        """A.2: the agent's own `svgq floor --json` export in its folders is no leak of the reference floor."""
        with open(self.path('scratch', 'floor.geojson'), 'w') as fh:
            fh.write('{}')
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])
        with open(self.path('scratch', 'edges.geojson'), 'w') as fh:
            fh.write('{}')
        self.assertTrue(sandbox.verify(self.folder, self.repo.root, pin=False))

    def test_a_retrace_calls_the_remap_hook(self):
        extracted(self.b, 100)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertIn('walls.svg', sandbox.read_manifest(self.folder))
        session.update_run(self.b, 'cartographer', end='then')
        extracted(self.b, 140)                                                 # the surveyor reran
        with mock.patch('tools.mapgen.sandbox.remap_traced', return_value=['3 ids kept, 1 new']) as hook:
            sandbox.build(self.b, self.repo.root, pin=False)
        old, new = hook.call_args[0][2:]
        self.assertEqual((os.path.relpath(old, self.folder), os.path.relpath(new, self.folder)),
                         (os.path.join('previous', 'walls.svg'), 'walls.svg'))
        self.assertIn('Traced ids: 3 ids kept, 1 new', self.start())
        self.assertEqual(sandbox.remap_traced(self.b, self.folder, old, new), [])     # no traced id drawn

    def test_a_retrace_renames_the_drawings_traced_ids(self):
        extracted(self.b, 100)
        sandbox.build(self.b, self.repo.root, pin=False)

        def read(*p):
            with open(self.path(*p), encoding='utf-8') as fh:
                return fh.read()
        ident = lambda: re.search(r'id="(wall-t[0-9a-f]+)"', read('walls.svg'))[1]
        a = ident()
        with open(self.path('out', 'drawing.svg'), 'w', encoding='utf-8') as fh:
            fh.write(PX_DRAWING.replace('id="wall-1"', f'id="{a}.2"'))
        extracted(self.b, 101)                                                 # the same line, 1 px south
        sandbox.build(self.b, self.repo.root, pin=False)
        b = ident()
        self.assertNotEqual(a, b)
        self.assertIn(f'id="{b}.2"', read('out', 'drawing.svg'))
        self.assertIn(f'renamed: {a}.2 -> {b}.2', self.start())
        extracted(self.b, 140)                                                 # another line
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertIn('data-trace-gone="1"', read('out', 'drawing.svg'))
        self.assertIn('changed by the retrace', self.start())

    def test_pins_warn_not_refuse(self):
        doc = session.load(self.b)
        doc['pins']['skills']['cartographer'] = 'old'
        session.save(self.b, doc)
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertIn('skill changed since the run pinned it', session.last_run(self.b, 'cartographer')
                      ['pin_warnings'][0])
        self.assertEqual(len(session.load(self.b)['warnings']), 1)

    def test_a_resumed_role_is_told_what_changed_in_its_guides(self):
        """Its session has the old rules in mind (review of #190, 2026-12-23)."""
        claude = os.path.join(self.repo.root, '.claude')
        if os.path.islink(claude):                                             # of its own, as this writes in it
            real = os.path.realpath(claude)
            os.remove(claude)
            for d in ('skills', 'agents'):
                shutil.copytree(os.path.join(real, d), os.path.join(claude, d))
        page = os.path.join(self.repo.root, zonefile.GUIDE, 'walls.html')

        def write(text):
            with open(page, 'w', encoding='utf-8') as fh:
                fh.write(text)
        self.assertNotIn('Your guides changed', self.start())
        write('<article id="W-01">\n<p>One.\n</article>\n<article id="W-02">\n<p>Two.\n</article>\n')
        sandbox.build(self.b, self.repo.root, pin=False)
        session.update_run(self.b, 'cartographer', end='then')
        write('<article id="W-01">\n<p>One.\n</article>\n<article id="W-02">\n<p>Other.\n</article>\n<article id="W-03">\n</article>\n')
        sandbox.build(self.b, self.repo.root, pin=False)
        line = 'Read these again; the new text holds: style-guide/walls.html (W-02, W-03).'
        self.assertIn(line, self.start())
        self.assertIn('Inputs changed since your last round: none.', self.start())
        sandbox.build(self.b, self.repo.root, pin=False)                       # refreshed before it was read
        self.assertIn(line, self.start())
        session.update_run(self.b, 'cartographer', end='then')
        sandbox.build(self.b, self.repo.root, pin=False)
        self.assertNotIn('Your guides changed', self.start())
        self.assertEqual(sandbox.guide_changes({'common.md': 'old', 'a.html': 'x'}, {'a.html': 'y'}, {'city.md': []}), {'a.html': []})


COVER_FAILS = {'passed': False, 'goal': 0.98, 'layers': [{'layer': 'ground', 'visible_share': 0.9}],
               'overall': {'visible_share': 0.9}}


class CoverTests(Sandbox):
    """The surveyor's cover check is the one role check left (2026-12-19): a failure copies nothing and the
    coordinator reruns or accepts it (SPEC 22.7). extract.cover_all and the replay are stood in for here."""

    def setUp(self):
        super().setUp()
        with open(os.path.join(self.b.zone, 'trim.json'), 'w') as fh:
            json.dump({'format': 'remapster-trim/2', 'trims': []}, fh)
        self.sfolder = sandbox.build(self.b, self.repo.root, pin=False, role='surveyor')
        self.trim = {'format': 'remapster-trim/2', 'trims': [{'name': 'ground'}]}
        with open(os.path.join(self.sfolder, 'out', 'trim.json'), 'w') as fh:
            json.dump(self.trim, fh)
        for p in (mock.patch('tools.mapgen.extract.cover_all', return_value=(None, COVER_FAILS, None)),
                  mock.patch('tools.mapgen.extract.read_trim', return_value=self.trim),
                  mock.patch('tools.mapgen.extract.build')):
            p.start()
            self.addCleanup(p.stop)

    def test_an_edit_while_cover_runs_is_not_overwritten(self):
        z = os.path.join(self.b.zone, 'trim.json')
        theirs = '{"format": "remapster-trim/2", "trims": [], "by": "a person"}'

        def slow(*a, **kw):                                                    # an editor saves while cover runs
            os.remove(z)
            with open(z, 'w') as fh:
                fh.write(theirs)
            return None, {**COVER_FAILS, 'passed': True}, None
        with mock.patch('tools.mapgen.extract.cover_all', side_effect=slow):
            with self.assertRaises(SystemExit) as e:
                sandbox.take_out(self.b, self.repo.root, role='surveyor')
        self.assertIn('their edit wins', str(e.exception))
        with open(z) as fh:
            self.assertEqual(fh.read(), theirs)

    def test_floor_marked_as_not_floor_is_said(self):
        """A poorly shown room marked as not floor leaves the shares: agent-out says how much, passed or refused."""
        marked = {'notfloor_u2': 61.5, 'notfloor': [{'by': 'L0.ops[0]', 'why': 'a cart', 'reached_u2': 60.0},
                                                    {'by': 'note house', 'why': 'a cutscene', 'reached_u2': 1.5}]}
        said = ('marked not floor, in none of these shares: 61.5 m.u.² of reached floor: L0.ops[0] 60 (a cart); '
                'note house 1.5 (a cutscene)')
        for passed in (False, True):
            rep = {**COVER_FAILS, **marked, 'passed': passed}
            with mock.patch('tools.mapgen.extract.cover_all', return_value=(None, rep, None)):
                if not passed:
                    with self.assertRaises(SystemExit) as e:
                        sandbox.take_out(self.b, self.repo.root, role='surveyor')
                    self.assertIn(said, str(e.exception))
                    continue
                copied = sandbox.take_out(self.b, self.repo.root, role='surveyor')
        line = sandbox.took_line(self.b, 'surveyor', copied)
        self.assertIn('copied trim.json to zones/; extract cover passed', line)
        self.assertIn(said, line)

    def test_the_coordinator_accepts_a_failed_trim(self):
        with self.assertRaises(SystemExit) as e:
            sandbox.take_out(self.b, self.repo.root, role='surveyor')
        self.assertIn('Recorded as surveyor-failure-1', str(e.exception))
        nxt = review.next_step(self.b)
        self.assertEqual((nxt['step'], nxt['cause']), ('surveyor', 'cover'))
        self.assertEqual(nxt['errors'], ['cover: trim ground shows 0.900 of its floor (goal 0.98)',
                                         'cover: all trims show 0.900 of the floor (goal 0.98)'])
        with open(os.path.join(self.sfolder, 'out', 'trim.json'), 'a') as fh:      # not what agent-out saw
            fh.write('\n')
        with self.assertRaises(SystemExit) as e:
            review.accept(self.b, 'cover', 'coordinator', 'the plaza is closed off')
        self.assertIn('out/ changed', str(e.exception))
        with open(os.path.join(self.sfolder, 'out', 'trim.json'), 'w') as fh:
            json.dump(self.trim, fh)
        with self.assertRaises(SystemExit):
            review.accept(self.b, 'cover', 'coordinator', ' ')                     # a reason is required
        acc = review.accept(self.b, 'cover', 'coordinator', 'the plaza is closed off')
        self.assertEqual((acc['stage'], acc['failure'], acc['by']), ('surveyor', 'surveyor-failure-1', 'coordinator'))
        with open(os.path.join(self.b.zone, 'trim.json')) as fh:
            self.assertEqual(json.load(fh), self.trim)
        doc = notes.status(self.b, 'surveyor')
        self.assertEqual(doc['accepted'], [acc])
        self.assertIsNone(review.open_failure(self.b, 'surveyor'))
        self.assertIn('the plaza is closed off', '\n'.join(review.accepted_md(self.b)))
        with self.assertRaises(SystemExit):
            review.accept(self.b, 'surveyor', 'coordinator', 'again')             # nothing open any more
        for name in ('drawcheck', 'decorcheck', 'check'):
            with self.assertRaises(SystemExit):
                review.stage_of(name)                                              # no stage any more


class SurveyorTests(Sandbox):
    """SPEC 21: the surveyor's sandbox holds its skill, notes, frame, game map and previous trim, and nothing of the
    drawing roles'."""
    def test_files(self):
        with open(os.path.join(self.b.zone, 'trim.json'), 'w') as fh:
            json.dump({'format': 'remapster-trim/2', 'trims': []}, fh)
        with open(os.path.join(self.b.zone, 'surveyor.feedback.json'), 'w') as fh:
            json.dump({'format': 'remapster-feedback/1', 'role': 'surveyor', 'remarks': [
                {'id': 'n', 'by': 'Spalose', 'at': '2026-12-15', 'kind': 'note', 'text': 'keep the fountain',
                 'units': 'map', 'applies_to': {'box': [1, 2, 3, 4]}}]}, fh)
        folder = sandbox.build(self.b, self.repo.root, pin=False, role='surveyor')
        man = sandbox.read_manifest(folder)
        self.assertEqual(sandbox.role_of(folder).name, 'surveyor')
        self.assertTrue(os.access(os.path.join(self.b.zone, 'surveyor.feedback.json'), os.W_OK))   # the editors edit feedback
        with open(os.path.join(folder, 'surveyor.feedback.json')) as fh:
            self.assertEqual(json.load(fh)['remarks'][0]['applies_to'], {'box': [1, 2, 3, 4], 'box_mu': [1, 2, 3, 4]})
        for rel in ('skill/SKILL.md', 'surveyor.feedback.json', 'trim.json', 'frame.json',
                    'gamemap.webp', 'gamemap.json', 'brief.md', 'walkable.geojson', 'walkable.floor-L0.png'):
            self.assertIn(rel, man, rel)
        with open(os.path.join(folder, 'walkable.geojson')) as fh:                     # in map units, as its folder
            self.assertEqual(json.load(fh)['features'][0]['geometry']['coordinates'][0][0], [220, 20])
        for rel in ('ximap.py', 'svgedit.py', 'features.geojson', 'texturemap.L0.webp', 'skill/labels.md',
                    'rooms.geojson'):                                  # the rooms' floors: SPEC 22.8, not for it
            self.assertNotIn(rel, man, rel)
        self.assertEqual(sandbox.verify(folder, self.repo.root, pin=False), [])
        os.makedirs(os.path.join(folder, 'scratch'), exist_ok=True)
        with open(os.path.join(folder, 'scratch', 'm.py'), 'w') as fh:
            fh.write('from skimage.measure import label\n')    # the surveyor measures; it draws nothing
        self.assertEqual(sandbox.verify(folder, self.repo.root, pin=False), [])
        self.assertTrue(os.access(os.path.join(folder, 'out', 'trim.json'), os.W_OK))   # its writable copy
        os.remove(os.path.join(folder, 'out', 'trim.json'))
        with self.assertRaises(SystemExit):
            sandbox.take_out(self.b, self.repo.root, role='surveyor')      # nothing in out/


class GalleryTests(Sandbox):
    """SPEC 9.5: agent-in copies the gallery but never a spot from the zone being drawn (the frame's zone 1)."""

    def setUp(self):
        super().setUp()
        assets = os.path.join(self.repo.root, 'assets')        # the temp repo links the real assets/: unlink examples
        os.unlink(assets)
        os.makedirs(os.path.join(assets, 'examples'))
        for part in os.listdir(os.path.join(TC.REPO, 'assets')):
            if part != 'examples':
                TC.link(os.path.join(TC.REPO, 'assets', part), os.path.join(assets, part))
        g = os.path.join(assets, 'examples', 'gallery')
        os.makedirs(g)
        spots = [{'id': 'own', 'map': '1', 'at': [0, 0], 'size': 8, 'caption': 'x'},
                 {'id': 'street', 'map': '230', 'at': [0, 0], 'size': 8, 'caption': 'y'}]
        with open(os.path.join(g, 'gallery.json'), 'w') as fh:
            json.dump({'spots': spots}, fh)
        for n in ('1-own', '230-street'):
            Image.new('RGB', (4, 4)).save(os.path.join(g, f'{n}.webp'))
        self.folder = sandbox.build(self.b, self.repo.root, force=True, pin=False)

    def test_other_zones_only(self):
        man = sandbox.read_manifest(self.folder)
        self.assertIn('gallery/230-street.webp', man)
        self.assertTrue(man['gallery/230-street.webp']['blob'])               # pinned like the style files
        self.assertIn('gallery/gallery.json', man)
        self.assertNotIn('gallery/1-own.webp', man)
        self.assertFalse(os.path.exists(self.path('gallery', '1-own.webp')))
        with open(self.path('gallery', 'gallery.json'), encoding='utf-8') as fh:
            self.assertEqual([s['id'] for s in json.load(fh)['spots']], ['street'])   # nor the left-out one's caption
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_target_zone_crop_fails_verify(self):
        os.chmod(self.path('gallery'), 0o755)
        shutil.copyfile(os.path.join(self.repo.root, 'assets', 'examples', 'gallery', '1-own.webp'),
                        self.path('gallery', '1-own.webp'))
        problems = sandbox.verify(self.folder, self.repo.root, pin=False)
        self.assertTrue(any('zone being drawn' in p for p in problems), problems)


class ProcessTests(Sandbox):
    """verify checks the sandbox, never the agent's process (2026-12-19): no rounds, no preview cap, and scratch
    scripts may run anything."""

    def test_bytecode_cache_is_not_a_stray_file(self):
        os.chmod(self.folder, 0o755)
        os.makedirs(self.path('__pycache__'))
        with open(self.path('__pycache__', 'view.cpython-313.pyc'), 'wb') as fh:
            fh.write(b'\0')
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_scratch_scripts_are_the_agents(self):
        """SPEC 22: the editor allows tracing, and with no checks left to run around, mapgen's code too."""
        for ok in ('from skimage.measure import find_contours\n', 'import cv2\n', 'cs = plt.contour(h)\n',
                   'poly = approximate_polygon(c, 1.0)\n', 'from tools.mapgen import compose\n'):
            with open(self.path('scratch', 'outline.py'), 'w') as fh:
                fh.write(ok)
            self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [], ok)
        with open(self.path('preview.log'), 'w') as fh:
            fh.write('a run log of old\n')
        self.assertTrue(any('preview.log: not placed' in p for p in sandbox.verify(self.folder, self.repo.root,
                                                                                    pin=False)))


class MeasureTests(Sandbox):
    """SPEC 22: measure.py traces the floors of a layer's height map as straight runs, and measures along a line."""

    def measure(self, *args):
        r = subprocess.run([sys.executable, self.path('measure.py'), *map(str, args)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse(os.path.exists(self.path('__pycache__')))
        return r.stdout

    def test_outline(self):
        out = self.measure('outline', 0, 0, 1024, 1024)
        self.assertIn('2 floors shown', out)                                  # the street steps 6 yalm at u 480
        self.assertIn('box 80 80 480 480', out)
        self.assertRegex(out, r'\(480\.0, (80|480)\.0\) -> \(480\.0, (480|80)\.0\)\s+100\.0')   # one straight run
        self.assertRegex(out, r'd="M\d+,\d+ L\d+,\d+ ')                      # on whole px
        only = self.measure('outline', 0, 0, 1024, 1024, '--at', 200, 200)
        self.assertIn('1 floors shown', only)
        self.assertIn('box edge', self.measure('outline', 200, 200, 400, 400))

    def test_line(self):
        out = self.measure('line', 40, 280, 920, 280)
        self.assertIn('step at (480', out)
        self.assertIn('0.0 -> 6.0 yalm', out)
        self.assertEqual(out.count('  nothing'), 2)


class XimapTests(Sandbox):
    """agent-in ships ximap.py (SPEC 26), and it reads the sandbox it is placed in."""

    def ximap(self, *args, code=0):
        r = subprocess.run([sys.executable, self.path('ximap.py'), 'crop', '900', '0', *map(str, args)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, code, r.stderr)
        self.err = r.stderr
        return {line.split()[-1]: line.split()[0] for line in r.stdout.splitlines()}

    def image(self, path):
        with Image.open(path) as im:
            return np.asarray(im.convert('RGB')).astype(int)

    def test_texture_crop_and_ruler(self):
        out = self.ximap('400,160', '656,416', '--zoom', '2', '--ruler', '--maps', 'texture')
        self.assertTrue(out['texture:L0'].startswith(self.path('views')))
        a = self.image(out['texture:L0'])
        self.assertEqual(a.shape[1], 512 + 2 * 38)                 # 256 px at zoom 2, and the ruler's margins
        self.assertEqual(tuple(a[300, 300]), (0, 120, 0))
        self.assertTrue((a[:, :38] < 100).any())                   # ruler ticks and numbers

    def test_steps(self):
        """`steps` marks the 6-yalm step at x = 480 in blue, and nothing on the flat street."""
        a = self.image(self.ximap('400,160', '560,320', '--zoom', '4', '--maps', 'steps')['steps:L0'])
        blue = (a[..., 2] > 200) & (a[..., 0] < 80)
        self.assertTrue(blue[120, (480 - 400) * 4 - 2:(480 - 400) * 4 + 3].any())
        self.assertFalse(blue[120, (420 - 400) * 4])

    def test_original_lined_up(self):
        a = self.image(self.ximap('360,160', '440,240', '--zoom', '4', '--maps', 'gamemap')['gamemap'])
        ys, xs = np.nonzero((a[..., 0] - a[..., 1]) > 150)
        self.assertAlmostEqual(xs.mean() / 4 + 360, 402, delta=1)   # the data's (400, 200) px, 4 px a pixel
        self.assertAlmostEqual(ys.mean() / 4 + 160, 202, delta=1)

    def test_height_and_no_preview(self):
        self.ximap('400,160', '656,416', '--maps', 'height')
        self.ximap('0,0', '64,64', '--maps', 'map', code=4)
        self.assertIn('compose 900 --preview', self.err)

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_drawing_overlay(self):
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(PX_DRAWING)
        a = self.image(self.ximap('800,200', '960,360', '--zoom', '2', '--maps', 'texture-overlay')['texture-overlay:L0'])
        red = (a[..., 0] > 200) & (a[..., 1] < 60)
        self.assertTrue(red[100, (880 - 800) * 2 - 3:(880 - 800) * 2 + 4].any())     # the east wall in red

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_preview_map(self):
        """compose --preview leaves preview/map.svg, which `map` draws at the zoom asked for."""
        from tools.mapgen import compose
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(PX_DRAWING)
        compose.build(self.b, self.repo.root, preview=True, png_size=512)
        self.assertTrue(os.path.exists(self.path('preview', 'map.svg')))
        a = self.image(self.ximap('800,200', '960,360', '--zoom', '8', '--maps', 'map')['map'])
        self.assertEqual(a.shape[:2], (1280, 1280))
        self.assertLess(a[400, (880 - 800) * 8].sum(), 300)          # the east wall in ink, drawn at this size



class WalkablePictureTests(unittest.TestCase):
    def test_a_hole_shows_the_other_level_under_it(self):
        """A level's floor with a hole over another level's floor: the hole shows that floor grey, not white."""
        from shapely.geometry import mapping
        ring = box(10, 10, 110, 110).difference(box(40, 40, 80, 80))
        doc = {'features': [{'type': 'Feature', 'properties': {'kind': 'walkable', 'level': 0},
                             'geometry': mapping(ring)},
                            {'type': 'Feature', 'properties': {'kind': 'walkable', 'level': 1},
                             'geometry': mapping(box(50, 50, 70, 70))}]}
        pics = sandbox.walkable_pictures(doc)
        self.assertEqual(sorted(pics), [0, 1])
        self.assertEqual(pics[0].getpixel((240, 240)), (215, 215, 215))      # level 1 in level 0's hole, at 60 x 4
        self.assertEqual(pics[0].getpixel((100, 100)), sandbox.WALK_RGB[0])
        self.assertEqual(pics[0].getpixel((170, 170)), (255, 255, 255))      # the hole, nothing under it
