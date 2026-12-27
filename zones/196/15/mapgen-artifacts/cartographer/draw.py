"""Writes out/drawing.svg: cavern outlines from walkable.geojson, simplified; the hall by hand."""
import json, math, re

ROOT = __file__.rsplit('/scratch/', 1)[0]
f = json.load(open(ROOT + '/walkable.geojson'))['features'][0]['geometry']['coordinates']
TOL = 1.3


def dp(p, tol):
    if len(p) < 3:
        return p
    (ax, ay), (bx, by) = p[0], p[-1]
    L = math.hypot(bx - ax, by - ay)
    best, k = -1, 0
    for i in range(1, len(p) - 1):
        x, y = p[i]
        d = abs((bx - ax) * (y - ay) - (by - ay) * (x - ax)) / L if L else math.hypot(x - ax, y - ay)
        if d > best:
            best, k = d, i
    if best <= tol:
        return [p[0], p[-1]]
    return dp(p[:k + 1], tol)[:-1] + dp(p[k:], tol)


def near(ring, pt):
    return min(range(len(ring)), key=lambda i: math.dist(ring[i], pt))


def run(ring, a, b):
    """The ring from the point nearest a to the one nearest b, simplified, in whole px."""
    r = ring[:-1] if ring[0] == ring[-1] else ring
    i, j = near(r, a), near(r, b)
    p = r[i:j + 1] if i <= j else r[i:] + r[:j + 1]
    out = []
    for x, y in dp(p, TOL):
        q = (round(x), round(y))
        if not out or out[-1] != q:
            out.append(q)
    return out


outer = f[0]
big = sorted(f[1:], key=len)[-2:]
west = min(big, key=lambda r: r[0][0])
east = max(big, key=lambda r: r[0][0])
pillars = [r for r in f[1:] if r is not west and r is not east]

# --- outer ring, piece by piece (counter-clockwise as in the data) ---
# passage to 196/17, loop tunnel's inner side, west side, south-west cavern, tunnel to door _5g2
# compose fades a way past only from 28 px on: this one starts at x 695, as the cavern's wall is near (F007)
w_inner = [(695, 730)] + run(outer, (699.5, 729.4), (948, 1127))[1:-1] + [(948, 1125), (951, 1128)]
g2_g1 = [(957, 1128), (960, 1125)] + run(outer, (959.1, 1127.3), (961.9, 941))[1:] + [(966, 928), (986, 928)] \
    + run(outer, (985.8, 946.9), (985.5, 1124.7)) + [(989, 1128)]
g1_g0 = [(995, 1128), (998, 1125)] + run(outer, (998.5, 1114.3), (996.6, 937.4)) + [(998, 928), (1018, 928)] \
    + run(outer, (1022.1, 941), (1024, 1116.4)) + [(1024, 1125), (1027, 1128)]
g0_pool = [(1033, 1128), (1036, 1125)] + run(outer, (1036, 1122.2), (1229.7, 1133.2))
pool = [(1241, 1132), (1250, 1129), (1255, 1124), (1257, 1119), (1254, 1113), (1246, 1108)]
pool_ne = [(1239, 1107)] + run(outer, (1223.6, 1106.9), (1318.1, 752)) + [(1318, 730)]
ne_w = [(1305, 730)] + run(outer, (1305.4, 741.2), (1051.1, 788)) \
    + [(1040, 775), (944, 775)] \
    + run(outer, (932.9, 788), (694.7, 742.3))

# --- the two rock masses beside the hall: their closed rings, the hall side by hand ---
hall_w = [(935, 801), (935, 810), (934, 826), (932, 838), (934, 847), (930, 850), (931, 855), (931, 877), (936, 884), (934, 896),
          (936, 908), (937, 924), (943, 928), (954, 928)]
hall_e = [(1049, 801), (1050, 810), (1048, 822), (1051, 836), (1050, 847), (1054, 850), (1053, 856), (1053, 880), (1046, 887), (1045, 893),
          (1040, 898), (1039, 908), (1039, 917), (1030, 928)]


def rock(ring, hall, first, last):
    """Closed ring: the hall side, then the rest from the point after its south end back to its north end."""
    r = ring[:-1]
    i, j = near(r, first), near(r, last)
    fw = r[i:j + 1] if i <= j else r[i:] + r[:j + 1]
    bw = (r[j:i + 1] if j <= i else r[j:] + r[:i + 1])[::-1]
    p = max(fw, bw, key=lambda q: max(math.dist(x, hall[0]) for x in q) + len(q) / 1000)
    return [(round(x), round(y)) for x, y in dp(p, TOL)]


rest_w = rock(west, hall_w, (951, 936), (926, 803))
rest_e = rock(east, hall_e, (1033, 936), (1058, 803))


def d(p, close=False):
    return 'M' + ' L'.join(f'{x},{y}' for x, y in p) + (' Z' if close else '')


def between(p, a, b):
    i, j = near(p, a), near(p, b)
    return p[i:j + 1]


groups = {}


def add(area, layer, cls, path, id, **kw):
    extra = ''.join(f' data-{k}="{v}"' for k, v in kw.items())
    groups.setdefault(area, []).append(f'<path id="{id}" class="{cls}" data-layer="{layer}"{extra} d="{path}"/>')


N, B = 'rm-s-wall', 'rm-s-wall_built'
FF, FB = 'rm-f-floor_field', 'rm-f-floor_built'

# floor: the whole ground, up to the pool's edge
shore = [(1236, 1115), (1234, 1121), (1235, 1128)]
ground = w_inner + g2_g1 + g1_g0 + g0_pool + [(1236, 1133)] + shore[::-1] + pool_ne + ne_w
def area(p):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))


def hole(p):
    return d(p if area(p) * area(ground) < 0 else p[::-1], True)


turned = ground[40:] + ground[:40]  # so that no passage lies on the closing stretch
rings = [d(turned, True), hole(hall_w + rest_w), hole(hall_e + rest_e)]
pil = []
for r in pillars:
    a = abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(r, r[1:])) / 2) / 2.56
    if a >= 9:
        pil.append(hole([(round(x), round(y)) for x, y in dp(r[:-1], .8)]))
# the open shaft in the north-east cavern (F001): people can drop to the tunnel of another map below
shaft = [(1191, 739), (1194, 739), (1195, 740), (1195, 743), (1194, 744), (1191, 744), (1190, 743), (1190, 740)]
add('caverns', 'floor-L0', FF, ' '.join(rings + pil + [hole(shaft)]), 'floor-1')
add('caverns', 'walls', N, hole(shaft), 'wall-17', hole='1')
ids = iter(range(1, 99))
for p in pil:
    add('caverns', 'walls', N, p, f'wall-{next(ids)}')
add('caverns', 'walls', N, d(w_inner), 'wall-tfa2c7')


def split(p, a, b, id, built, second=None):
    i, j = p.index(a), p.index(b)
    add('caverns', 'walls', N, d(p[:i + 1]), id)
    add('caverns', 'walls', N, d(p[j:]), second or id + '.1')
    add('middle-hall', 'walls', B, d(p[i:j + 1]), built)


split(g2_g1, (966, 928), (986, 928), 'wall-ta4af5', 'wall-18', 'wall-22')
split(g1_g0, (998, 928), (1018, 928), 'wall-t4d350', 'wall-19')
add('caverns', 'walls', N, d(g0_pool + pool + pool_ne), f'wall-{next(ids)}')
split(ne_w, (1051, 788), (933, 788), 'wall-t1b763', 'wall-20')
add('caverns', 'walls', N, d(hall_w + rest_w, True), 'wall-t66e2a')
add('caverns', 'walls', N, d([(1030, 928)] + rest_e + hall_e[:hall_e.index((1039, 908)) + 1]), 'wall-t3cf90')
add('middle-hall', 'walls', B, 'M1039,908 L1039,917 L1030,928', 'wall-21')

# --- the terrace's step (41.9 to 43.5 yalms) at the wide bays (F003): from the wall, open at the other end ---
for k, p in enumerate([
    [(1163, 731), (1170, 733), (1176, 738), (1186, 735)],  # north-east cavern
    [(1203, 870), (1198, 867), (1192, 862), (1181, 866)],
    [(779, 667), (786, 669), (792, 674), (804, 671)],      # north-west cavern
    [(819, 806), (814, 803), (808, 798), (797, 802)],
    [(731, 715), (733, 722), (738, 728), (735, 739)],
    [(869, 757), (867, 750), (862, 744), (865, 733)],
    [(779, 923), (786, 925), (792, 930), (804, 927)],      # west cavern
    [(779, 1125), (786, 1123), (792, 1117), (804, 1121)],
    [(731, 971), (733, 978), (738, 984), (735, 995)],
    [(731, 1077), (733, 1070), (738, 1064), (735, 1053)],
    [(1253, 971), (1251, 978), (1246, 984), (1249, 995)],  # east cavern
], 5):
    add('caverns', 'walls', N, d(p), f'ledge-{k}')

# --- the hall ---
H = 'middle-hall'
north = [p for p in ne_w if 930 < p[0] < 1054 and p[1] < 789]
add(H, 'floor-L0', FB, d([(935, 810), (935, 801)] + north[::-1] + [(1049, 801), (1050, 810)], True), 'floor-2')
for k, (a, b) in enumerate([(948, 960), (986, 998), (1024, 1036)], 16):
    add(H, 'floor-L0', 'rm-f-paper', f'M{a},810 L{a},782 L{b},782 L{b},810 Z', f'floor-{k}')
add(H, 'walls', B, 'M935,810 L1050,810', 'ledge-t04fb3')
add(H, 'walls', N, 'M947,810 L949,826 L948,838 L944,846 L934,847', 'ledge-t787be')
add(H, 'walls', N, 'M963,810 L961,822 L960,836 L964,847 L971,854 L978,853 L984,845 L985,830 L986,810', 'ledge-t0b6b5')
add(H, 'walls', N, 'M998,810 L999,830 L1000,842 L1006,852 L1013,854 L1020,848 L1024,836 L1023,822 L1021,810', 'ledge-tefca8')
add(H, 'walls', N, 'M1037,810 L1035,826 L1036,838 L1040,846 L1050,847', 'ledge-t728ce')
# side ledges
W = 'M931,855 L939,857 L945,864 L945,870 L938,877 L931,877'
E = 'M1053,856 L1042,857 L1038,862 L1037,869 L1040,876 L1044,880 L1053,880'
add(H, 'floor-L1', FB, W + ' Z', 'floor-3')
add(H, 'floor-L0', FB, E + ' Z', 'floor-4')
add(H, 'walls', B, W, 'ledge-1')
add(H, 'walls', B, E, 'ledge-td78a2')
# lower platform and landing, with their flights
add(H, 'floor-L0', FB, 'M978,881 L990,881 L994,878 L1003,878 L1008,884 L1008,893 L1012,893 L1012,908 L1000,908 L982,908 L982,904 L969,904 '
    'L969,887 L978,887 Z', 'floor-5')
add(H, 'walls', B, 'M981,881 L990,881 L994,878 L1003,878 L1008,884 L1008,893', 'ledge-tf1557')
add(H, 'walls', B, 'M969,904 L969,887 L989,887', 'ledge-t4d3a9')
add(H, 'walls', B, 'M984,893 L1012,893 L1012,908 L1000,908', 'ledge-t39df2')
# west and east decks
add(H, 'floor-L0', FB, 'M947,904 L982,904 L982,928 L947,928 Z', 'floor-6')
add(H, 'floor-L0', FB, 'M1000,908 L1039,908 L1039,917 L1030,928 L1000,928 Z', 'floor-7')
add(H, 'walls', B, 'M936,908 L947,904 L982,904', 'ledge-tf9cc5')
add(H, 'walls', B, 'M1012,908 L1039,908', 'ledge-2')
add(H, 'walls', B, 'M947,904 L947,928', 'ledge-4')
# upper deck, and the way under it
add(H, 'floor-L1', FB, 'M982,900 L1000,900 L1000,928 L982,928 Z', 'floor-8')
add(H, 'walls', B, 'M982,928 L982,900 L1000,900', 'ledge-tca048')
add(H, 'walls', B, 'M991,908 L1000,908 L1000,928', 'ledge-3')
add(H, 'walls-hidden', N, 'M982,911 L1000,911', 'wall-91')
add(H, 'walls-hidden', N, 'M982,924 L1000,924', 'wall-92')

# --- passages ---
P = 'passages'
add(P, 'context', FF, 'M695,730 L695,742 L724,742 L724,730 Z', 'floor-11', covered='no')
add(P, 'context', FF, 'M1305,730 L1305,697 L1318,697 L1318,730 Z', 'floor-12', covered='no')
for k, (a, b) in enumerate([(948, 960), (986, 998), (1024, 1036)], 3):
    add(P, 'context', FF, f'M{a + 3},1128 L{a},1138 L{a},1160 L{b},1160 L{b},1138 L{b - 3},1128 Z', f'floor-{k+10}', covered='no')

# the three ways through the doors under the north deck: their sides only, their floors are floor-16 to floor-18
for k, x in enumerate([948, 960, 986, 998, 1024, 1036], 93):
    add(H, 'walls-hidden', N, f'M{x},810 L{x},782', f'wall-{k}')

src = open(ROOT + '/drawing.svg').read()
head = src[:src.index('</defs>') + 7]
names = {'caverns': 'Caverns and Tunnels', H: 'Middle Hall', P: 'Passages'}
body = '\n'.join(f'<g id="{k}" data-name="{names[k]}">\n' + '\n'.join(v) + '\n</g>' for k, v in groups.items())
open(ROOT + '/out/drawing.svg', 'w').write(f'{head}\n{body}\n</svg>\n')
print({k: len(v) for k, v in groups.items()}, 'pillars', len(pil))
print('rest_w', rest_w)
print('rest_e', rest_e)
