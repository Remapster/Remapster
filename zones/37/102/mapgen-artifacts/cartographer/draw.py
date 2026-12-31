"""Writes the groups of out/drawing.svg. The map mirrors about x=1024; each wing repeats 320 px further east."""
import re
P = 'out/drawing.svg'


def d(pts, close=False):
    return 'M' + ' L'.join(f'{x},{y}' for x, y in pts) + (' Z' if close else '')


def mir(pts, m=2048):
    return [(m - x, y) for x, y in pts]


def sh(pts, dx):
    return [(x + dx, y) for x, y in pts]


def wall(i, pts, extra='', close=False):
    return f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{extra} d="{d(pts, close)}"/>'


def floor(i, paths, lvl=0):
    dd = ' '.join(d(p, True) for p in paths)
    return f'<path id="{i}" class="rm-f-floor_built" data-layer="floor-L{lvl}" fill-rule="evenodd" d="{dd}"/>'


groups = []

# main hall, down to the two north doorways (middle at y=972)
north = [(768, 795), (768, 748), (800, 716), (848, 716), (859, 711), (864, 700), (864, 572), (848, 556),
         (848, 508), (880, 476), (928, 476), (944, 492)]
north = north + mir(north)[::-1]
west_s = [(768, 795), (768, 876), (784, 892), (816, 892), (827, 897), (832, 908), (832, 960), (850, 960)]
jamb_w = [(850, 960), (850, 972)]
inner = [(878, 960), (896, 960), (896, 908), (901, 897), (912, 892), (944, 892), (960, 876), (960, 844)]
notch = [(960, 844), (960, 828), (965, 817), (976, 812)]
notch = notch + mir(notch)[::-1]
fl = (north + mir(west_s)[1:] + mir(jamb_w)[1:] + mir([(878, 972)]) + mir(inner) + notch[::-1][1:]
      + inner[::-1][1:] + [(878, 972)] + jamb_w[::-1] + west_s[::-1][1:-1])
g = [floor('floor-1', [fl]),
     wall('wall-tae1a0', north), wall('wall-tc5228', west_s), wall('wall-t3f154', mir(west_s)),
     wall('wall-t9ca8d', inner), wall('wall-taf246', mir(inner)), wall('wall-te7fbf', notch)]
up = [(768, 795), (884, 795)]
lo = [(840, 844), (960, 844)]
g += [wall('ledge-1', up), wall('ledge-2', mir(up)), wall('ledge-3', lo), wall('ledge-4', mir(lo)),
      wall('ledge-t87888', [(960, 556), (1088, 556)]), wall('ledge-t39053', [(960, 748), (1088, 748)]),
      wall('ledge-taff22', [(928, 588), (928, 716)]), wall('ledge-tebff5', [(1120, 588), (1120, 716)])]
groups.append(('main-hall', 'Main Hall', g))

for dx, side, ids, n in ((0, 'west', ('tdf73e', 't5596e', 'tb54ee', 'tcaa3f'), 2),
                         (320, 'east', ('tbf519', 't15bab', 'tfc988', 't94f4a'), 3)):
    # wing: from the north doorway (y=972) to the south doorway (y=1290)
    nw = [(850, 972), (850, 984), (832, 984), (832, 1004), (768, 1004), (736, 1036), (736, 1084), (731, 1095),
          (720, 1100), (704, 1100)]
    sw = [(704, 1100), (704, 1164), (816, 1164), (827, 1169), (832, 1180), (832, 1284), (850, 1284)]
    ne, se = mir(nw, 1728), mir(sw, 1728)
    fl = nw + sw[1:] + [(850, 1290), (878, 1290)] + se[::-1] + ne[::-1][1:]
    N = lambda p: sh(p, dx)
    g = [floor(f'floor-{n}', [N(fl)])]
    # both piers of the north doorway close here; the wall between the wings (x=1024) is drawn once, by the west wing
    g.append(wall(f'wall-{ids[0]}', N([(850, 960)] + nw)))
    g.append(wall(f'wall-{ids[1]}', N([(878, 960)] + ne)))
    g.append(wall(f'wall-{ids[2]}', N(sw if side == 'west' else sw[1:])))
    g.append(wall(f'wall-{ids[3]}', N(se)))
    r = [(816, 1004), (834, 1022), (834, 1100)]
    a = 5 if side == 'west' else 7
    g += [wall(f'ledge-{a}', N(r)), wall(f'ledge-{a + 1}', N(mir(r, 1728)))]
    groups.append((f'{side}-wing', f'{side.title()} Wing', g))

for dx, side, ids, n in ((0, 'west', ('wall-1', 'wall-2'), 4), (320, 'east', ('wall-3', 'wall-te77f3'), 5)):
    # corridor and teleporter chamber; centre of the ring 864,1484, outer radius 32
    lft = [(850, 1284), (850, 1298), (827, 1298), (827, 1408), (812, 1408), (772, 1476), (795, 1516), (820, 1503)]
    rgt = mir(lft, 1728)
    hexa = [(846, 1422), (829, 1436), (805, 1476), (820, 1503), (825, 1512), (841, 1540), (887, 1540), (903, 1512), (908, 1503), (923, 1476), (899, 1436), (882, 1422)]
    ring = [(882, 1458), (892, 1468), (896, 1484), (892, 1500), (880, 1512), (864, 1516), (848, 1512), (836, 1500),
            (832, 1484), (836, 1468), (846, 1458)]
    N = lambda p: sh(p, dx)
    # two piers shut the way round the shaft: the floor falls into a north and a south part
    south = [(825, 1512), (800, 1526), (824, 1568), (904, 1568), (928, 1526), (903, 1512)]
    fl = ([(850, 1290)] + lft[1:] + [(805, 1476), (829, 1436), (846, 1422), (882, 1422), (899, 1436), (923, 1476)]
          + rgt[::-1][:-1] + [(878, 1290)])
    k = 1 if side == 'west' else 3
    g = [floor(f'floor-{n}', [N(fl), N(south + [(887, 1540), (841, 1540)])]),
         floor(f'floor-{n + 2}', [N([(846, 1408), (882, 1408)] + ring)], 1),
         wall(ids[0], N(lft)), wall(ids[1], N(rgt)),
         wall('wall-%d' % (4 if k == 1 else 5), N(south)),
         wall('wall-%d' % (6 if k == 1 else 7), N(hexa + ring), ' data-hole="1"' if k == 1 else ' data-pit="1"', True)]
    b = 9 if side == 'west' else 11
    g += [wall(f'ledge-{b}', N([(846, 1370), (846, 1422)])), wall(f'ledge-{b + 1}', N([(882, 1370), (882, 1422)]))]
    groups.append((f'{side}-teleporter', f'{side.title()} Teleporter', g))

s = open(P).read()
s = s[:s.index('</defs>') + 7]
for i, name, g in groups:
    s += f'\n<g id="{i}" data-name="{name}">\n' + '\n'.join(g) + '\n</g>'
open(P, 'w').write(s + '\n</svg>\n')
