"""SPEC 48: what a map is composed from, and the maps that a change on master touches."""
import fnmatch
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from lxml import etree

from tools.mapgen import compose, made, rendered as RD
from tools.mapgen.tests import test_compose as TC
from tools.mapgen.tests.test_advance import ME

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
MAP = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><g id="walls"/></svg>'


def zone_doc(zone, *maps, name='Test Zone', **more):
    """A zone.json: maps as (id, {fields})."""
    return json.dumps({'format': 'remapster-zone/1', 'zone': zone, 'name': name, 'type': 'city', **more, 'maps': [
        {'id': i, 'name': f'Floor {i}', 'remapster': i + 1, 'image': None, **kw} for i, kw in maps]})


class Repository(unittest.TestCase):
    """A git repository with 900/0, 900/1 (zone 900), 901/0 and its alternate 902/0, all finished."""
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = os.path.join(os.path.realpath(tmp.name), 'repo')
        os.makedirs(self.root)
        self.git('init', '-q', '-b', 'master')
        self.first = self.commit('first', {'readme.md': 'x'})
        world = {'regions': [{'name': 'Region', 'children': [{'zone': z, 'name': f'Zone {z}'} for z in (900, 901, 902)]}], 'other': []}
        files = {'zones/900/zone.json': zone_doc(900, (0, {}), (1, {})), 'zones/901/zone.json': zone_doc(901, (0, {})),
                 'zones/902/zone.json': zone_doc(902, (0, {'alternate_of': '901/0'})), RD.WORLD: json.dumps(world),
                 'zones/902/0/alternate.patch': 'alternate 902/0 of 901/0, format 2\n'}
        for key in ('900/0', '900/1', '901/0', '902/0'):
            files |= {f'zones/{key}/map.svg': MAP, f'zones/{key}/labels.json': '{}', f'zones/{key}/{RD.PICTURE}': f'picture of {key}'}
            if key != '902/0':
                files |= {f'zones/{key}/drawing.svg': 'd', f'zones/{key}/decor.svg': 'd'}
        self.at = self.commit('start', files)
        self.repo = RD.Repo(self.root)

    def git(self, *args):
        return subprocess.run(['git', '-C', self.root, *args], capture_output=True, text=True, check=True,
                              env={**os.environ, **ME}).stdout.strip()

    def commit(self, what, files=()):
        """Write files (None takes one away) and commit them. Returns the commit."""
        for p, text in dict(files).items():
            at = os.path.join(self.root, *p.split('/'))
            if text is None:
                os.remove(at)
                continue
            os.makedirs(os.path.dirname(at), exist_ok=True)
            with open(at, 'w', newline='\n') as fh:
                fh.write(text)
        self.git('add', '-A', '--', *dict(files))
        self.git('commit', '-q', '--allow-empty', '-m', what)
        return self.git('rev-parse', 'HEAD')


class Touched(Repository):
    def maps(self, files):
        """{map: the changed files, 'of <original>' after those of an original} for a commit with these files."""
        a = self.git('rev-parse', 'HEAD')
        b = self.commit('change', files)
        return {k: sorted(r.path + (f' of {r.original}' if r.original else '') for r in v)
                for k, v in RD.touched(RD.Repo(self.root), a, b).items()}

    def test_a_file_that_compose_reads(self):
        self.assertEqual(self.maps({'zones/900/1/decor.svg': 'new', 'zones/900/1/title.json': '{}'}),
                         {'900/1': ['zones/900/1/decor.svg', 'zones/900/1/title.json']})
        self.assertEqual(self.maps({'zones/900/1/map.svg': MAP + ' '}), {'900/1': ['zones/900/1/map.svg']})

    def test_what_nobody_draws_from(self):
        self.assertEqual(self.maps({f'zones/900/0/{n}': 'new' for n in (
            RD.PICTURE, 'findings.json', 'cartographer.status.json', 'cartographer.history.json',
            'handoff.json', 'reports/cartographer.md', 'mapgen-artifacts/run.json', 'mapgen-artifacts/drawing.svg', 'walkable.geojson')}
            | {'zones/900/debrief.json': '[]', 'zones/900/review.json': '{}', 'zones/900/first-addon.json': '{}', 'assets/paper/default.webp': 'x', 'tools/mapgen/compose.py': 'x'}), {})

    def test_zone_json_counts_for_the_titles_it_changes(self):
        z = 'zones/900/zone.json'
        self.assertEqual(self.maps({z: zone_doc(900, (0, {}), (1, {}), type='dungeon')}), {})
        self.assertEqual(self.maps({z: zone_doc(900, (0, {}), (1, {'name': 'Cellar'}))}), {'900/1': [z]})
        self.assertEqual(self.maps({z: zone_doc(900, (0, {}), (1, {}), name='Other')}), {'900/0': [z], '900/1': [z]})
        self.assertEqual(self.maps({z: zone_doc(900, (0, {'level': 0}), (1, {'level': 1}), name='Other')}), {'900/0': [z], '900/1': [z]})
        # a third map that nobody has drawn yet gets no ticket of it
        self.assertEqual(self.maps({z: zone_doc(900, (0, {}), (1, {}), (2, {}), name='Third')}), {'900/0': [z], '900/1': [z]})

    def test_a_new_number_counts_for_its_title_and_for_the_exits_that_show_it(self):
        z, x = 'zones/900/zone.json', 'zones/901/exits.generated.json'
        exits = lambda *to: json.dumps({'exits': [{'map': 0, 'x': i, 'y': 0, 'ref': f'z{i}->900/a{i}', 'to': {'zone': 900, 'map': m}}
                                                  for i, m in enumerate(to)]})
        self.assertEqual(self.maps({z: zone_doc(900, (0, {'visual_id': 1}), (1, {'visual_id': 2}))}), {})     # as Remapster's was
        self.assertEqual(self.maps({x: exits(0, 0)}), {})                                                     # both to one map
        self.assertEqual(self.maps({x: exits(0, 1)}), {'901/0': [x]})
        self.assertEqual(self.maps({z: zone_doc(900, (0, {'visual_id': 1}), (1, {'visual_id': 3}))}), {'900/1': [z], '901/0': [z]})
        self.assertEqual(self.maps({z: zone_doc(900, (0, {'visual_id': 1}), (1, {'visual_id': 3, 'visual_id_uncertain': True}))}), {})
        self.assertTrue(RD.is_input(x))

    def test_a_new_number_does_not_count_for_a_map_line_by_hand(self):
        z = 'zones/900/zone.json'
        self.maps({'zones/900/0/title.json': '{"by_hand": {"line": "Map #2"}}', 'zones/900/1/title.json': '{"by_hand": {"line": ""}}'})
        self.assertEqual(self.maps({z: zone_doc(900, (0, {'visual_id': 2}), (1, {'visual_id': 3}))}), {'900/1': [z]})
        self.assertEqual(self.maps({z: zone_doc(900, (0, {'visual_id': 2}), (1, {'visual_id': 3}), name='Other')}),
                         {'900/0': [z], '900/1': [z]})

    def test_world_json_counts_for_the_zones_whose_theme_changed(self):
        world = {'regions': [{'name': 'Region', 'children': [{'zone': 900, 'name': 'Renamed'}, {'zone': 901, 'name': 'Zone 901', 'theme': 'past'},
                                                             {'zone': 902, 'name': 'Zone 902'}]}], 'other': []}
        self.assertEqual(self.maps({RD.WORLD: json.dumps(world)}), {'901/0': [RD.WORLD]})
        world['regions'].append({'name': 'New', 'children': [{'zone': 903, 'name': 'Zone 903', 'theme': 'past'}]})
        self.assertEqual(self.maps({RD.WORLD: json.dumps(world)}), {})

    def test_an_original_touches_its_alternate(self):
        self.assertEqual(self.maps({'zones/901/0/drawing.svg': 'new'}), {
            '901/0': ['zones/901/0/drawing.svg'], '902/0': ['zones/901/0/drawing.svg of 901/0']})
        for name, too in (('labels.json', True), ('title.json', False), ('map.svg', False)):
            p = f'zones/901/0/{name}'
            self.assertEqual(self.maps({p: '{"labels": []}'}), {'901/0': [p], **({'902/0': [f'{p} of 901/0']} if too else {})})
        self.assertEqual(self.maps({'zones/902/0/alternate.patch': 'alternate 902/0 of 901/0, format 2\nmore\n'}),
                         {'902/0': ['zones/902/0/alternate.patch']})

    def test_the_marks_in_zone_json_are_the_list_of_alternates(self):
        self.commit('marks', {'zones/903/zone.json': zone_doc(903, (4, {'alternate_of': '901'}), (5, {'alternate_of': '901/0'})),   # 901: its one map
                              'zones/903/4/map.svg': MAP})
        self.assertEqual(self.maps({'zones/901/0/drawing.svg': 'new'}).keys(), {'901/0', '902/0', '903/4'})         # 903/5 is not drawn yet
        repo = RD.Repo(self.root)
        self.assertEqual(repo.originals(repo.commit('HEAD')), {'902/0': '901/0', '903/4': '901/0', '903/5': '901/0'})
        self.assertEqual(repo.originals(self.first), {})

    def test_feedback_of_the_editors(self):
        said = lambda *xs: json.dumps({'format': 'remapster-feedback/1', 'role': 'cartographer', 'remarks': [
            {'id': i, 'by': by, 'at': at, 'kind': 'draw', 'text': text, 'why': 'w'} for i, by, at, text in xs]})
        p, a = 'zones/901/0/cartographer.feedback.json', ('gate', 'Akaden', '2026-12-24', 'Draw the gate')
        both = {'901/0': [p], '902/0': [f'{p} of 901/0']}
        self.assertEqual(self.maps({p: said()}), {})                                                # a file without a remark
        self.assertEqual(self.maps({p: said(a)}), both)
        self.assertEqual(self.maps({p: said(('gate', 'Spalose', '2026-12-25', 'Draw the gate')) + '\n'}), {})      # says the same
        self.assertEqual(self.maps({p: said(('gate', 'Akaden', '2026-12-24', 'Draw the gate open'))}), both)
        self.assertEqual(self.maps({p: said()}), both)
        self.assertEqual(self.maps({'zones/902/0/reviewer.feedback.json': said(a)}), {'902/0': ['zones/902/0/reviewer.feedback.json']})
        self.assertEqual(self.maps({'zones/904/0/cartographer.feedback.json': said(a)}), {})        # never drawn: its first run has it
        self.assertEqual(self.maps({'zones/901/0/cartographer.status.json': said(a)}), {})

    def test_a_map_that_goes(self):
        self.assertEqual(self.maps({'zones/900/1/map.svg': None}), {'900/1': ['zones/900/1/map.svg']})

    def test_the_real_themes_are_found(self):
        with open(os.path.join(REPO, *RD.WORLD.split('/')), encoding='utf-8') as fh:
            text = fh.read()
        found = RD.themes(json.loads(text))
        self.assertGreater(len(found), 5)
        self.assertEqual(len(found), text.count('"theme":'))

    def test_a_picture_made_again(self):
        a = self.commit('picture', {f'zones/900/0/{RD.PICTURE}': 'another', 'zones/900/1/decor.svg': 'x', f'zones/901/0/{RD.PICTURE}': None})
        self.assertEqual(RD.remade(RD.Repo(self.root), self.at, a), {'900/0'})


@unittest.skipUnless(TC.HAVE_RSVG, 'needs rsvg-convert')
class Reads(unittest.TestCase):
    def test_the_list_is_what_compose_opens(self):
        """compose of a synthetic map with every file there is, twice, so that it has a map.svg to go on from: it opens in the map's
        folder what the list names and nothing else."""
        opened, watch = set(), [False]
        real = etree.parse

        def note(path):
            if watch[0] and isinstance(path, (str, bytes, os.PathLike)):
                opened.add(os.path.realpath(os.fsdecode(path)))

        def parse(source, *a, **kw):              # lxml opens a path by itself, which no audit hook sees
            note(source)
            return real(source, *a, **kw)
        sys.addaudithook(lambda event, args: note(args[0]) if event == 'open' and watch[0] else None)
        with TC.TempRepo() as repo:
            b = repo.bundle(TC.TERRACES, {0: TC.street(lambda x, y: x * 0.0), 1: TC.walkway()}, decor=TC.GATE_FLIGHT, labels=[])
            for name in ('settings.json', 'title.json', 'compass.json', 'handoff.json', 'findings.json', 'trim.json', 'debrief.json',
                         'reviewer.status.json', 'cartographer.feedback.json'):
                if not os.path.exists(os.path.join(b.zone, name)):
                    with open(os.path.join(b.zone, name), 'w') as fh:
                        fh.write('{}')
            repo.ornaments({'format': 'remapster-ornaments/1', 'zone': 1, 'map': 1, 'generator': {}, 'generated': [], 'manual': [],
                            'overrides': {}})
            compose.build(b, repo.root)
            with open(os.path.join(b.zone, 'decor.svg'), 'a') as fh:      # else its own pictures of the last time do
                fh.write('\n')
            try:
                watch[0] = True
                with mock.patch.object(etree, 'parse', parse):
                    compose.build(b, repo.root)
            finally:
                watch[0] = False
            folder = os.path.realpath(b.zone) + os.sep
            names = {p[len(folder):].replace(os.sep, '/') for p in opened if p.startswith(folder)}
        known = lambda n: any(fnmatch.fnmatchcase(n, p) for p in RD.FILES + RD.CHECKED)
        passing = lambda n: n.startswith('.') or n.endswith('map.png') or re.search(r'\.tmp\d*$', n)
        self.assertEqual({n for n in names if not known(n) and not passing(n)}, set())
        for name in ('drawing.svg', 'decor.svg', 'labels.json', 'title.json', 'heightmap.L0.webp', 'heightmap.L0.json', 'map.svg',
                     'frame.json', 'ornaments.json', 'settings.json'):
            self.assertIn(name, names)

    def test_made_py_takes_its_part_from_the_list(self):
        self.assertEqual(made.INPUTS['compose'], list(RD.COMPOSED))


if __name__ == '__main__':
    unittest.main()
