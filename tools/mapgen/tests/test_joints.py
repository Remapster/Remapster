"""joints.py (SPEC 40): a line that meets another ends inside it, whatever the angle, the widths and the kinds."""
import itertools
import math
import os
import re
import unittest

import numpy as np
from lxml import etree

from .. import compose, joints
from .test_compose import FLOOR, HEAD, RING, TOKENS, TempRepo, decor, parse, street

CSS = '<style>' + ''.join(f'.rm-m-{n}{{stroke-width:{s["width_px"] / 4};stroke-linecap:{s["cap"]};stroke-linejoin:{s["join"]}}}'
                          for n, s in TOKENS['strokes'].items()) + '</style>'
KINDS = {'natural': ('wall', '1.0'), 'built': ('wall_built', None), 'room': ('room', None), 'building': ('building', None)}


def line(key, pts, kind, **more):
    stroke, seed = KINDS[kind]
    return joints.Line((key, 0, 0), pts, stroke, TOKENS, seed and f'{seed}.{key}', **more)


def drawn(*lines, plan=True):
    """The lines as compose draws them, in a small map.svg."""
    if plan:
        joints.plan(list(lines), TOKENS)
    out = []
    for ln in lines:
        name = f'wall-{ln.key[0]}'
        if not plan or ln.uneven is None:
            if not plan:
                d, style, fill, bends = 'M' + ' L'.join(f'{x},{y}' for x, y in ln.pts), None, '', ''
            else:
                d, style, fill, bends = compose.straight([ln], TOKENS)
            style = f' style="{style}"' if style else ''
            out.append(f'<g id="{name}"><path class="rm-m-{ln.stroke}" d="{d}"{style}/>' + (f'<path class="rm-f-ink" d="{fill}"/>' if fill else '')
                       + (f'<path class="rm-m-{ln.stroke}" style="stroke-linecap:butt" d="{bends}"/>' if bends else '') + '</g>')
        else:
            out.append(f'<path id="{name}" class="rm-f-ink" d="{compose.D.outline_d(ln.middle, ln.half, ln.closed, ln.taper)}"/>')
    return etree.fromstring(HEAD.replace('>', f'>{CSS}<g id="walls">', 1) + ''.join(out) + '</g></svg>')


def turned(deg, far, near=0.0, at=(100, 100)):
    """A line toward `at` from `far` map units away, under `deg` degrees; it stops `near` before it (past it: negative)."""
    u = np.array([math.cos(math.radians(deg)), -math.sin(math.radians(deg))])
    return [tuple(np.array(at) + u * far), tuple(np.array(at) + u * near)]


class Joints(unittest.TestCase):
    def test_a_t_of_every_mix_and_angle_is_closed(self):
        """Exactly on the line, up to 5 px short of it and up to 3 px past it."""
        for a, b in itertools.product(KINDS, KINDS):
            for deg in (30, 45, 70, 90, 110, 150):
                for near in (0, 0.3, 1.2 * math.sin(math.radians(deg)), -0.7):
                    root = drawn(line(1, [(60, 100), (140, 100)], a), line(2, turned(deg, 30, near), b))
                    self.assertEqual(joints.faults(root), [], (a, b, deg, near))

    def test_corners_and_three_lines_at_one_point(self):
        for a, b, c in itertools.product(KINDS, repeat=3):
            for degs in ((90, 180, 300), (45, 135, 270), (20, 160, 250)):
                root = drawn(*(line(n, turned(d, 30), k) for n, (d, k) in enumerate(zip(degs, (a, b, c)))))
                self.assertEqual(joints.faults(root), [], (a, b, c, degs))
        for a, b in itertools.product(KINDS, repeat=2):
            for deg in (60, 90, 135):
                self.assertEqual(joints.faults(drawn(line(1, turned(0, 30), a), line(2, turned(deg, 30), b))), [], (a, b, deg))

    def test_the_check_finds_both_faults(self):
        """As the lines were drawn before: a square end through a thinner line, one that stops short, a corner with a notch."""
        flat = [(60, 100), (140, 100)]
        kinds = lambda root: {f[0] for f in joints.faults(root)}
        self.assertEqual(kinds(drawn(line(1, flat, 'room'), line(2, turned(45, 30), 'built'), plan=False)), {'poke'})
        self.assertEqual(kinds(drawn(line(1, flat, 'built'), line(2, turned(90, 30, -0.9), 'built'), plan=False)), {'poke'})
        self.assertEqual(kinds(drawn(line(1, flat, 'built'), line(2, turned(90, 30, 1.0), 'room'), plan=False)), {'gap'})
        self.assertEqual(kinds(drawn(line(1, turned(0, 30), 'room'), line(2, turned(90, 30), 'room'), plan=False)), {'notch'})

    def test_openings_stay_open(self):
        def ends(*lines):
            joints.plan(list(lines), TOKENS)
            return [tuple(np.round(p, 2)) for ln in lines for p in (ln.pts[0], ln.pts[-1])]
        door = [line(1, [(60, 100), (99, 100)], 'built'), line(2, [(100.2, 100), (140, 100)], 'built')]         # 5 px wide
        self.assertEqual(ends(*door), [(60, 100), (99, 100), (100.2, 100), (140, 100)])
        mouth = [line(1, [(60, 100), (100, 100)], 'built'), line(2, [(101, 101), (101, 140)], 'built')]         # at a corner
        self.assertEqual(ends(*mouth), [(60, 100), (100, 100), (101, 101), (101, 140)])
        jambs = [line(1, [(60, 100), (140, 100)], 'built'), line(2, [(90, 130), (90, 99.1)], 'room'), line(3, [(90, 80), (90, 96)], 'room')]
        self.assertEqual(ends(*jambs)[2:4], [(90, 130), (90, 99.1)])
        short = [line(1, [(60, 100), (140, 100)], 'built'), line(2, [(60, 103), (140, 103)], 'built'),                       # 194/1, 155/3: 2 px
                 line(3, [(90, 90), (90, 100.5)], 'built'), line(4, [(90, 113), (90, 102.5)], 'built')]
        self.assertEqual(ends(*short)[4:], [(90, 90), (90, 100.5), (90, 113), (90, 102.5)])

    def test_a_straight_line_is_never_turned(self):
        for near in (0.8, -0.8, 0.1):
            post = line(2, [(100, 140), (100, 100 + near)], 'built')
            joints.plan([line(1, [(60, 95), (140, 105)], 'room'), post], TOKENS)
            self.assertEqual({round(x, 6) for x, _ in post.pts}, {100.0})
        side = line(2, [(100, 100.2), (180, 100.2)], 'built')                 # goes on a hair beside the first
        joints.plan([line(1, [(60, 100), (100, 100)], 'built'), side], TOKENS)
        self.assertEqual({y for _, y in side.pts}, {100.2})

    def test_what_goes_on_for_longer_is_drawn_so(self):
        long = line(2, [(100, 140), (100, 98.5)], 'built')                    # 6 px past the line: a corner's edge, say
        joints.plan([line(1, [(60, 100), (140, 100)], 'built'), long], TOKENS)
        self.assertEqual(long.pts[-1], (100, 98.5))

    def test_a_natural_line_moves_over_at_its_end_only(self):
        own, met = line(2, turned(70, 60), 'natural'), line(2, turned(70, 60), 'natural')
        joints.plan([own], TOKENS)
        joints.plan([line(1, [(60, 100), (140, 100)], 'built'), met], TOKENS)
        far = np.hypot(*(met.middle - (100, 100)).T) > joints.BLEND + 1
        self.assertTrue(np.allclose(own.middle[far], met.middle[far]))
        wide = met.half * 2 * 4
        self.assertTrue(wide.min() >= 2.25 - 1e-9 and wide.max() <= 3 + 1e-9)

    def test_a_composed_map_has_no_fault(self):
        """Built, natural and room lines, a ledge, a coast and a building, drawn a little short and long."""
        drawing = HEAD + f'''<g id="floor-L0">{FLOOR}</g>
<g id="interiors"><path id="room" class="rm-m-detail" d="M40,60 L40,40 L80,40 L80,60 M50,60 L70,60"/></g>
<g id="buildings"><path id="shed" class="rm-m-building" d="M190,40 L190,21 M190,40 L219,40"/></g>
<g id="walls">{RING}<path id="mid" class="rm-m-wall_built" d="M120,20.6 L120,119"/><path id="ledge" class="rm-m-wall" d="M121,70 L160,74 L219.2,70"/>
<path id="spur" class="rm-m-wall" d="M160,73.5 L170,119.3"/><path id="slant" class="rm-m-wall_built" d="M100,120 L120.6,99.4"/></g></svg>'''
        sea = '<path id="sea" class="rm-f-water" d="M220,20 L494,20 L494,120 L220,120 Z"/>'
        dec = decor('', sea).replace('<g id="decorations"/>', '<g id="decorations"><path id="coast" class="rm-m-decoration" d="M220,20 L300,10 L494,20"/></g>')
        with TempRepo() as repo:
            b = repo.bundle(drawing, {0: street(lambda x, y: np.zeros_like(x))}, decor=dec)
            root = parse(compose.build(b, repo.root))
            path = os.path.join(b.zone, 'map.svg')
            self.assertEqual(joints.faults(path), [])
            with open(path, encoding='utf-8') as fh:
                text = fh.read()
        self.assertEqual(joints.faults(root), [])
        old = re.sub(r'stroke-linecap:round', 'stroke-linecap:square', text)         # as if a square end met another line
        self.assertTrue(joints.faults(etree.fromstring(old.encode())))


if __name__ == '__main__':
    unittest.main()
