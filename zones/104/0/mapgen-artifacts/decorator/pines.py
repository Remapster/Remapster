# remark pine-stencil: conifer -> pine-1 / pine-2, feet kept, width / kind / mirror chosen for the most free room
import re, sys, random, json, math
from shapely.geometry import LineString, Polygon, Point, box
from shapely.ops import unary_union
from shapely import affinity

def pts(d): return [tuple(map(float, p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)', d)]
def at(s, k):
    m = re.search(r'[ <]%s="([^"]+)"' % k, s)
    return m and m[1]

ST = {}
for n, W, H, ax, ay in (('pine-1', 28, 38, 14.9, 35.6), ('pine-2', 28, 35, 13.6, 33)):
    t = open(f'style/stencils/{n}.svg').read()
    d = re.search(r'class="rm-f-tree" d="(M[^"]+)"', t)[1]
    p = []
    for c, a in re.findall(r'([MLQ])([^MLQZ]+)', d):
        v = list(map(float, a.split()))
        if c in 'ML':
            p.append((v[0], v[1]))
        else:
            for i in range(0, len(v), 4):
                (x0, y0), (x1, y1), (x2, y2) = p[-1], v[i:i+2], v[i+2:i+4]
                for k in range(1, 6):
                    u = k / 5
                    p.append(((1-u)**2*x0+2*u*(1-u)*x1+u*u*x2, (1-u)**2*y0+2*u*(1-u)*y1+u*u*y2))
    ST[n] = (affinity.translate(Polygon(p).buffer(0), -ax, -ay), W, H, ax, ay)

def shape(n, w, mir, X, Y):
    k = w / 28
    return affinity.translate(affinity.scale(ST[n][0], -k if mir else k, k, origin=(0, 0)), X, Y)

src = open('decor.svg').read()          # the decor as it came in
dr = open('drawing.svg').read()
LINES = {}                              # id -> geometry with its half width
for s in re.findall(r'<path [^>]*>', dr):
    c = at(s, 'class') or ''
    if c.startswith('rm-s'):
        LINES[at(s, 'id')] = unary_union([LineString(pts(x)) for x in at(s, 'd').split('M') if len(pts(x)) > 1]).buffer(1.5 if 'wall' in c else 1)
for s in re.findall(r'<(?:path|circle|rect) [^>]*>', src):
    i, c, d = at(s, 'id'), at(s, 'class'), at(s, 'd')
    hw = 0 if c.startswith('rm-f') else 1
    if '<circle' in s:
        g = Point(float(at(s, 'cx')), float(at(s, 'cy'))).buffer(float(at(s, 'r')) + hw)
    elif '<rect' in s:
        x, y, w, h = (float(at(s, k)) for k in ('x', 'y', 'width', 'height'))
        g = box(x, y, x+w, y+h).buffer(1.25)
    elif 'data-chain' in s:
        g = LineString(pts(d)).buffer(7)
    elif c.startswith('rm-f'):
        g = unary_union([Polygon(pts(x)).buffer(0) for x in d.split('M') if len(pts(x)) > 2])
        if i.startswith('water.'): g = g.buffer(1)
    else:
        g = LineString(pts(d)).buffer(1)
    LINES[i] = g
lab = json.load(open('out/labels.json'))
for l in lab['labels']:                 # leaders; the text boxes come from svgq labels, passed in below
    if 'leader' in l:
        a = l['anchor']['map']; o = l['label']['offset']
        q = [tuple(a)] + [(a[0]+x, a[1]+y) for x, y in l['leader']['points']] + [(a[0]+o[0], a[1]+o[1])]
        LINES['leader ' + l['id']] = LineString(q).buffer(1)
LINES['name Spore Hollow'] = box(1315.3, 754.3, 1450.7, 781.6)
LINES['name Outpost'] = box(1257, 1051.7, 1376.3, 1087.4)
trees = {}
for s in re.findall(r'<use [^>]*/>', src):
    x, y, w, h = (float(at(s, k)) for k in ('x', 'y', 'width', 'height'))
    if '#rm-conifer' in s:
        trees[at(s, 'id')] = (s, x + w/2, y + h*54/56, 'scale(-1' in s)
    elif 'hill' in s:
        LINES[at(s, 'id')] = Polygon([(x+w*.5, y), (x+w, y+h), (x, y+h)])
    elif 'mountain' in s:
        LINES[at(s, 'id')] = Polygon([(x+w*.5, y), (x+w, y+h), (x, y+h)])
    else:
        LINES[at(s, 'id')] = box(x, y, x+w, y+h)
NEW = {'tree-11': (1214, 819), 'tree-40': (903, 1424), 'tree-41': (989, 1460), 'tree-island': (1055, 681)}
FOOT = {i: NEW.get(i, (round(t[1], 1), round(t[2], 1))) for i, t in trees.items()}
print(len(FOOT), 'trees')
WID = [22, 23, 24, 25, 26]
OPT = {}
for i, (X, Y) in FOOT.items():
    near = {k: g for k, g in LINES.items() if g.distance(Point(X, Y-15)) < 45}
    if i == 'tree-island':
        near = {k: g for k, g in near.items() if k != 'water.lake'}
    OPT[i] = []
    for n in ST:
        for w in ([22] if i == 'tree-island' else WID):
            for m in (0, 1):
                s = shape(n, w, m, X, Y)
                c = min(((g.distance(s), k) for k, g in near.items()), default=(99, ''))
                OPT[i].append((n, w, m, s, c))
ids = list(FOOT)
NB = [(a, b) for k, a in enumerate(ids) for b in ids[k+1:] if math.dist(FOOT[a], FOOT[b]) < 62]
random.seed(104)
pick = {i: random.randrange(len(OPT[i])) for i in ids}
def cost(p):
    o = {i: OPT[i][p[i]] for i in ids}
    c = 0
    for i in ids:
        d = o[i][4][0]
        c += 60 * max(0, 2 - d)**2 + 3 * max(0, 4 - d)
    for a, b in NB:
        A, B = o[a], o[b]
        d = A[3].distance(B[3])
        c += 60 * max(0, 3 - d)**2
        if A[0] == B[0] and A[2] == B[2]: c += 12 if abs(A[1]-B[1]) < 2 else 5
        elif A[1] == B[1]: c += 1
    c += 4 * abs(sum(o[i][0] == 'pine-1' for i in ids) - 28) + 4 * abs(sum(o[i][2] for i in ids) - 28)
    c += 40 * abs(sum(o[i][1] for i in ids) / 56 - 24)
    return c
cur = cost(pick); best = (cur, dict(pick)); T = 30
for it in range(60000):
    i = random.choice(ids); old = pick[i]
    pick[i] = random.randrange(len(OPT[i]))
    c = cost(pick)
    if c < cur or random.random() < math.exp((cur - c) / T): cur = c
    else: pick[i] = old
    if cur < best[0]: best = (cur, dict(pick))
    T = max(.05, T * .9998)
pick = best[1]; o = {i: OPT[i][pick[i]] for i in ids}
print('cost', round(best[0]), 'pine-1', sum(v[0] == 'pine-1' for v in o.values()), 'mirrored', sum(v[2] for v in o.values()),
      'widths', {w: sum(v[1] == w for v in o.values()) for w in WID})
for i in ids:
    if o[i][4][0] < 2.5:
        print('tight', i, FOOT[i], o[i][:3], 'nearest %.1f %s' % o[i][4], '| best possible %.1f' % max(q[4][0] for q in OPT[i]))
for a, b in NB:
    d = o[a][3].distance(o[b][3])
    if d < 4: print('pair', a, b, round(d, 1))
    if o[a][0] == o[b][0] and o[a][2] == o[b][2]: print('alike', a, b, o[a][1], o[b][1])
if '--write' in sys.argv:
    out = src
    for i in ids:
        n, w, m, s, c = o[i]; X, Y = FOOT[i]; _, W, H, ax, ay = ST[n]; k = w / 28
        t = f' transform="translate({2*X:g} 0) scale(-1 1)"' if m else ''
        new = f'<use id="{i}" href="#rm-{n}" data-tree="pine" data-layer="decorations" x="{X-ax*k:.1f}" y="{Y-ay*k:.1f}" width="{w}" height="{H*k:.1f}"{t}/>'
        out = out.replace(trees[i][0], new)
    open('out/decor.svg', 'w').write(out)
