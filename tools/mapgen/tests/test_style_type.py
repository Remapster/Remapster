"""The type of a map (SPEC 37): zone.json says it, setup writes it into frame.json, a drawn map keeps it."""
import os
import tempfile
import unittest

from tools.mapgen import features, frame, params as P, zonefile as Z
from tools.mapgen.bundle import Bundle


class Types(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.repo = d.name

    def zone(self, n=900, maps=({'id': 0},), **style):
        os.makedirs(os.path.join(self.repo, 'zones', str(n)), exist_ok=True)
        with open(Z.path(n, self.repo), 'w') as fh:
            fh.write(Z.text({'format': Z.FORMAT, 'zone': n, 'name': 'Z', **style, 'maps': [dict(m) for m in maps]}))

    def kinds(self, key='900', n_records=1, **kw):
        p = P.effective(key, 900, n_records, self.repo, **kw)
        return p['theme_kind'], p['wade'], p['reach']

    def test_the_type_decides_the_look_and_nothing_else(self):
        for kind, theme in Z.LOOKS.items():
            self.zone(type=kind, wade=True)
            self.assertEqual(self.kinds(), (theme, True, 'on'))
            self.assertEqual(self.kinds(n_records=5), (theme, True, 'off'))
        self.zone(type='battlefield', look='world', wade=False)
        self.assertEqual(Z.style_of('900', self.repo), ('battlefield', 'world', None))
        self.assertEqual(self.kinds(), ('field', False, 'on'))

    def test_a_map_of_its_own_type(self):
        self.zone(maps=({'id': 1}, {'id': 2, 'type': 'battlefield', 'look': 'dungeon', 'wade': True}), type='city', wade=False)
        self.assertEqual(Z.style_of('900/1', self.repo)[:2], ('city', 'city'))
        self.assertEqual(Z.style_of('900/2', self.repo)[:2], ('battlefield', 'dungeon'))
        self.assertEqual([Z.wade_of(k, self.repo) for k in ('900/1', '900/2')], [False, True])

    def test_missing_or_unknown_is_a_dungeon_and_said(self):
        for style, why in (({}, 'has no type'), ({'type': 'castle'}, "unknown type 'castle'")):
            self.zone(**style)
            kind, look, said = Z.style_of('900', self.repo)
            self.assertEqual((kind, look), ('dungeon', 'dungeon'))
            self.assertIn(why, said)
        self.assertEqual(self.kinds(), ('dungeon', True, 'on'))                 # wading as it was for one or two maps
        self.assertEqual(self.kinds(n_records=3), ('dungeon', False, 'off'))
        self.zone(type='battlefield')
        self.assertEqual(Z.style_of('900', self.repo)[:2], ('battlefield', 'dungeon'))

    def drawn(self, **more):
        b = Bundle('900', self.repo)
        os.makedirs(b.zone, exist_ok=True)
        b.write_json({'params': {'theme_kind': 'dungeon', 'wade': False}, **more}, 'frame.json')
        with open(os.path.join(b.zone, 'drawing.svg'), 'w') as fh:
            fh.write('<svg/>')
        return b

    def test_a_drawn_map_keeps_its_type_until_it_is_fresh(self):
        self.zone(type='battlefield', look='world', wade=True)
        b = self.drawn()
        self.assertEqual(self.kinds(drawn=frame.drawn(b)), ('dungeon', False, 'on'))
        said = Z.style_lines(b)
        self.assertEqual(len(said), 2)
        self.assertIn('is drawn as dungeon, zone.json now says battlefield (look: world): `mapgen fresh 900/0` takes it', said[0])
        self.assertIn('wading off, zone.json now says on', said[1])
        os.remove(os.path.join(b.zone, 'drawing.svg'))                          # what `mapgen fresh` does
        self.assertIsNone(frame.drawn(b))
        self.assertEqual((self.kinds(), Z.style_lines(b)), (('field', True, 'on'), []))

    def test_nothing_to_say_of_a_map_that_fits(self):
        self.zone(type='dungeon', wade=False)
        self.assertEqual(Z.style_lines(self.drawn()), [])
        self.zone(type='battlefield', look='dungeon', wade=False)
        self.assertEqual(Z.style_lines(self.drawn(type='battlefield', look='dungeon')), [])

    def test_the_guide_of_a_map(self):
        names = lambda *s, role=None: [n.split('/')[1][:-5] for n, _ in Z.guides(s, role) if n.endswith('.html')]
        every = list(Z.GUIDE_PAGES)
        self.assertEqual(names(Z.frame_style({'params': {'theme_kind': 'field'}})), [*every, 'world'])
        self.assertEqual(names(('battlefield', 'dungeon'), role='reviewer'), [*every, 'battlefield', 'dungeon'])
        self.assertEqual(sorted(names(('city', 'city'), ('dungeon', 'dungeon'))), sorted([*every, 'city', 'dungeon']))
        self.assertEqual(names(('city', 'city'), role='surveyor'), ['index', 'floor', 'exits', 'city'])
        self.assertEqual(names(('city', 'city'), role='decorator'), ['index', 'exits', 'water', 'labels', 'city'])

    def test_an_editor_sets_it(self):
        self.zone(maps=({'id': 1}, {'id': 2}))
        Z.set_style('900', 'dungeon', wade=False, repo=self.repo)
        Z.set_style('900/2', 'battlefield', repo=self.repo)
        doc = Z.load(900, self.repo)
        self.assertEqual(list(doc), ['format', 'zone', 'name', 'type', 'wade', 'maps'])
        self.assertEqual((doc['type'], doc['wade'], doc['maps'][1]),
                         ('dungeon', False, {'id': 2, 'type': 'battlefield', 'look': 'dungeon'}))
        Z.set_style('900/2', 'world', repo=self.repo)
        self.assertEqual(Z.load(900, self.repo)['maps'][1], {'id': 2, 'type': 'world'})
        for bad in (lambda: Z.set_style('900', look='city', repo=self.repo), lambda: Z.set_style('901', 'city', repo=self.repo),
                    lambda: Z.set_style('900/7', 'city', repo=self.repo)):
            with self.assertRaises(SystemExit):
                bad()

    def test_the_look_where_an_exit_leads(self):
        self.zone(type='battlefield', look='city')
        style = lambda z: features.exit_style('town', Z.LOOKS[Z.zone_look(z, self.repo)])
        self.assertEqual([style(z) for z in (900, 242, 901)], ['label.exit.city', 'label.exit.city', 'label.exit.field'])


if __name__ == '__main__':
    unittest.main()
