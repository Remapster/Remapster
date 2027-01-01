import unittest

from tools.gatherers.missing import lua, missing


def marker(kind, x=0.0, y=0.0, **more):
    return {'marker': kind, 'map': 0, 'x': x, 'y': y, 'position': 'calculated', **more}


class Missing(unittest.TestCase):
    def test_only_what_our_markers_show(self):
        slots = [f'Home Point #{n}' for n in range(1, 6)]
        self.assertEqual(missing(slots, [marker('homepoint_1'), marker('homepoint_2', 90)]),
                         [('Home Point #1', 1), ('Home Point #2', 1)])
        self.assertEqual(missing(slots, []), [])
        self.assertEqual(missing([], [marker('survival_guide')]), [])

    def test_as_many_as_we_know_of(self):
        self.assertEqual(missing(['Field Manual'] * 3, [marker('field_manual')]), [('Field Manual', 1)])
        self.assertEqual(missing(['Scalable Area'] * 4, [marker('climbing'), marker('climbing', 90)]), [('Scalable Area', 4)])

    def test_a_thing_drawn_twice_counts_once(self):
        self.assertEqual(missing(['Grounds Tome'] * 4, [marker('grounds_tome'), marker('grounds_tome', 1, map=1)]),
                         [('Grounds Tome', 1)])

    def test_names_that_differ_need_all_of_them(self):
        names = ['KS-01 Martello', 'KS-02 Martello']
        self.assertEqual(missing(names, [marker('martello')]), [])
        self.assertEqual(missing(names, [marker('martello'), marker('martello', 90)]), [(n, 1) for n in names])

    def test_no_bivouacs(self):
        self.assertEqual(missing(['Waypoint'] * 3, [marker(k, x) for k, x in (('waypoint_fs', 0), ('waypoint_1', 90), ('waypoint_2', 180))]),
                         [('Waypoint', 1)])

    def test_what_we_have_is_not_missing(self):
        names = ['Waypoint'] * 2
        ours = [marker('waypoint_1'), marker('waypoint_2', 90)]
        self.assertEqual(missing(names, ours, ['Waypoint']), [('Waypoint', 2)])
        self.assertEqual(missing(names, ours, ['Waypoint'] * 2), [])
        self.assertEqual(missing(['Telepoint'], [marker('telepoint', position='exact')]), [])
        self.assertEqual(missing(['Telepoint'], [marker('telepoint', position='exact', source='community')]), [('Telepoint', 1)])

    def test_the_file(self):
        self.assertIn("[7] = { zone = 'Attohwa\\'s',\n        { 'Lever', 6 },\n    },", lua([(7, "Attohwa's", [('Lever', 6)])], 'x'))


if __name__ == '__main__':
    unittest.main()
