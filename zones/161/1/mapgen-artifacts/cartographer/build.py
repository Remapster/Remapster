# Gives the drawing of r0, which r2 went back to (F002); r1 differed at the west gate.
"""Writes out/drawing.svg for 161/1: halls symmetric about y = 992."""
import re

W, H = 'rm-s-wall_built', 'rm-f-floor_built'


def pts(d, mirror):
    """Path data on whole px; mirror turns the north half into the south half."""
    if not mirror:
        return d
    return re.sub(r'(-?\d+),(-?\d+)', lambda m: f'{m[1]},{1984 - int(m[2])}', d)


groups = []


def area(gid, name, items):
    out = [f'<g id="{gid}" data-name="{name}">']
    for i in items:
        out.append(i)
    out.append('</g>')
    groups.append('\n'.join(out))


def floor(i, d, m=False):
    return f'<path id="{i}" class="{H}" data-layer="floor-L0" d="{pts(d, m)}"/>'


def ctx(i, d, cov=None, m=False):
    c = f' data-covered="{cov}"' if cov else ''
    return f'<path id="{i}" class="{H}" data-layer="context"{c} d="{pts(d, m)}"/>'


def wall(i, d, m=False):
    return f'<path id="{i}" class="{W}" data-layer="walls" d="{pts(d, m)}"/>'


def room(i, d, m=False):
    return f'<path id="{i}" class="rm-s-room" data-layer="interiors" d="{pts(d, m)}"/>'


HALL = 'M775,839 L825,839 L825,889 L806,889 L806,903 L794,903 L794,889 L775,889 Z'
CORR = 'M825,858 L912,858 L912,848 L944,848 L944,880 L934,880 L934,980 L922,980 L922,880 L912,880 L912,870 L825,870 Z'
ROOM = 'M861,870 L867,870 L867,912 L880,912 L880,944 L848,944 L848,912 L861,912 Z'
ROOML = 'M861,870 L861,912 L848,912 L848,944 L880,944 L880,912 L867,912 L867,870'

for m, k, n in ((False, 'north', 'North'), (True, 'south', 'South')):
    a = (['wall-t9c911', 'wall-t80f91', 'ledge-t3911f', 'ledge-t9bca6'] if not m else
         ['wall-ta8a5d', 'wall-t8afd5', 'ledge-t05c31', 'ledge-t9e116'])
    b = ['wall-t3fcbc', 'wall-t3ef2a', 'wall-t8fd64'] if not m else ['wall-t0349c', 'wall-t12cbe', 'wall-t8c2b9']
    area(f'{k}-hall', f'{n} Hall', [
        floor(f'floor-{k}-hall', HALL, m),
        # west side, on through the link into the cross-shaped hall and the west gate
        wall(a[0], 'M825,858 L825,839 L775,839 L775,889 L794,889 L794,903 L775,903 L775,967 L704,967', m),
        # east side, on into the cross-shaped hall as far as the way east
        wall(a[1], 'M825,870 L825,889 L806,889 L806,903 L825,903 L825,967 L889,967 L889,986', m),
        # raised middle, with the sides of the ramp
        wall(a[2], 'M798,858 L787,858 L787,851 L813,851 L813,858 L825,858', m),
        wall(a[3], 'M798,870 L787,870 L787,877 L813,877 L813,870 L825,870', m),
    ])
    area(f'{k}-corridor', f'{n} Corridor', [
        floor(f'floor-{k}-corridor', CORR, m),
        wall(b[0], 'M825,858 L912,858 L912,848 L944,848 L944,880 L934,880 L934,980', m),
        wall(b[1], 'M825,870 L861,870', m),
        wall(b[2], 'M867,870 L912,870 L912,880 L922,880 L922,980 L916,980 L916,986', m),
    ])
    area(f'{k}-room', f'{n} Room', [
        floor(f'floor-{k}-room', ROOM, m),
        room(f'room-{k}', ROOML, m),
    ])

area('cross-hall', 'Cross-shaped Hall', [
    floor('floor-cross-hall',
          'M775,903 L825,903 L825,967 L889,967 L889,986 L916,986 L916,998 L889,998 L889,1017 L825,1017 L825,1081 '
          'L775,1081 L775,1017 L704,1017 L704,1005 L732,1005 L732,999 L726,999 L726,985 L732,985 L732,979 L704,979 '
          'L704,967 L775,967 Z'),
    wall('ledge-t2c978', 'M704,979 L787,979 L787,914 L813,914 L813,979 L878,979 L878,986 L916,986'),
    wall('ledge-b', 'M704,1005 L787,1005 L787,1070 L813,1070 L813,1005 L878,1005 L878,998 L916,998'),
    wall('wall-t26cf2', 'M732,979 L732,985 L726,985'),
    wall('wall-b', 'M732,1005 L732,999 L726,999'),
    ctx('context-west-north', 'M704,967 L704,979 L672,979 L672,967 Z'),
    ctx('context-west-middle', 'M726,985 L726,999 L672,999 L672,985 Z'),
    ctx('context-west-south', 'M704,1005 L704,1017 L672,1017 L672,1005 Z'),
])

area('east-corridor', 'East Corridor', [
    floor('floor-east-corridor',
          'M916,980 L980,980 L980,916 L1132,916 L1132,1044 L1254,1044 L1254,1068 L1108,1068 L1108,940 L1004,940 '
          'L1004,1004 L916,1004 Z'),
    wall('wall-ta7ad9', 'M934,980 L980,980 L980,916 L1132,916 L1132,1044 L1254,1044'),
    wall('wall-tc5ff2', 'M934,1004 L1004,1004 L1004,940 L1108,940 L1108,1068 L1254,1068'),
])

area('east-gate', 'East Gate', [
    floor('floor-east-gate', 'M1254,1050 L1304,1050 L1304,1062 L1254,1062 Z'),
    ctx('context-xarcabard', 'M1304,1050 L1384,1050 L1384,1062 L1304,1062 Z', 'no'),
    wall('wall-t173d0', 'M1254,1030 L1254,1050 L1304,1050'),
    wall('wall-ta2224', 'M1254,1082 L1254,1062 L1304,1062'),
    wall('wall-t519d1', 'M1254,1030 L1280,1030 L1280,1050'),
    wall('wall-t2d339', 'M1254,1082 L1280,1082 L1280,1062'),
])

area('outer-walls', 'Outer Walls', [
    wall('wall-outer-west-north', 'M712,716 L712,944 L728,967'),
    wall('wall-outer-west-south', 'M712,1290 L712,1040 L728,1017'),
    wall('wall-outer-east-north', 'M1272,716 L1272,1006 L1258,1029'),
    wall('wall-outer-east-south', 'M1272,1296 L1272,1106 L1258,1083'),
])

p = 'out/drawing.svg'
text = '\n'.join(groups)
n = {}


def number(m):
    if re.match(r'(wall|ledge)-t[0-9a-f]{5}$', m[1]):
        return m[0]
    k = m[1].split('-')[0]
    k = {'context': 'floor', 'room': 'floor'}.get(k, k)
    n[k] = n.get(k, 0) + 1
    return f'<path id="{k}-{n[k]}"'


text = re.sub(r'<path id="([^"]+)"', number, text)
head = open('drawing.svg').read().split('</defs>')[0] + '</defs>\n'
open(p, 'w').write(head + text + '\n</svg>\n')
