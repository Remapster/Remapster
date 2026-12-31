"""Round r0: take out the rock stencils and the Spire from above, put in the spire and grid-edge stencils."""
import json, re
P = 'out/decor.svg'
s = open('decor.svg').read()
st = {k: json.load(open('style/stencils.json')) for k in ('x',)}['x']
def find(o, k):
    if isinstance(o, dict):
        if k in o: return o[k]
        for v in o.values():
            r = find(v, k)
            if r: return r
S = {n: find(st, f'grid-edge-{n}') for n in (1, 2, 3)}

s = re.sub(r'<use id="rock-1[3-8]"[^>]*/>\n', '', s)
s = re.sub(r'<path id="spire-[a-z]+"[^>]*/>\n', '', s)

W, N, E, SE, SO, SP = ('western-ground', 'northern-ground', 'eastern-ground', 'southeastern-ground', 'southern-ground', 'spire-of-vahzl')
# area, cell, x, y, stencil, width, mirrored, turn
G = [
 (E,'L-4',1502,555,1,32,0,0),(N,'F-5',766,613,3,32,0,0),(N,'G-5',894,677,1,32,1,0),(N,'I-5',1146,614,3,32,0,0),
 (E,'K-5',1414,612,3,32,0,0),(W,'E-7',699,869,2,42,0,0),(W,'G-7',900,869,3,32,1,0),(E,'N-7',1735,870,3,32,0,0),
 (SO,'I-8',1162,998,1,32,0,0),(SE,'K-8',1421,999,2,42,0,0),(SP,'E-9',700,1135,3,32,1,0),
 (N,'E-5',664,687,2,42,1,90),(N,'J-5',1237,602,1,32,1,90),(E,'N-5',1750,611,2,42,1,90),(E,'N-7',1770,911,1,18,1,90),
 (SO,'I-8',1185,1057,1,18,1,90),(SO,'I-9',1121,1179,2,42,1,90),(SE,'M-9',1627,1095,1,32,0,90),(SP,'G-10',850,1271,3,32,1,90),
 (SE,'M-10',1697,1234,2,42,0,90),(SO,'J-11',1245,1400,1,18,1,90),(SO,'J-12',1241,1483,3,32,1,90),
 (N,'H-6',967,729,2,42,0,180),(W,'C-7',415,865,1,32,1,180),(E,'J-7',1300,864,1,32,0,180),(E,'L-7',1569,854,2,42,1,180),
 (W,'D-8',521,989,1,32,0,180),(W,'E-8',628,1055,2,42,1,180),(W,'G-8',840,1050,2,42,0,180),(W,'H-8',1012,992,3,32,1,180),
 (SE,'J-10',1298,1248,3,32,1,180),(SP,'F-11',782,1357,2,42,1,180),(SE,'K-11',1400,1370,2,42,0,180),(SE,'L-11',1543,1434,3,32,1,180),
 (SE,'M-11',1638,1366,1,32,0,180),
 (E,'J-6',1255,759,1,32,1,270),(W,'B-7',292,835,3,32,0,270),(SP,'F-9',727,1200,1,18,0,270),(SO,'H-10',1060,1283,1,32,0,270),
 (SO,'G-11',939,1443,1,32,0,270),(E,'K-6',1381,761,1,32,0,270),
]
assert len(G) == 41, len(G)
add = {}
for i, (area, cell, x, y, n, w, m, turn) in enumerate(G, 1):
    (sw, sh), (ax, ay) = S[n]['size_px'], S[n]['anchor_px']
    k = w / sw
    t = ' '.join(([f'rotate({turn} {x} {y})'] if turn else []) + ([f'translate({2*x} 0) scale(-1 1)'] if m else []))
    t = f' transform="{t}"' if t else ''
    add.setdefault(area, []).append(
        f'<use id="grid-{i}" data-layer="decorations" href="#rm-grid-edge-{n}" x="{x-ax*k:.1f}" y="{y-ay*k:.1f}" width="{w}" height="{sh*k:.1f}"{t}/>\n')
add[SP].insert(0, '<use id="spire" data-layer="landmarks" href="#rm-spire" x="764.5" y="1170" width="71" height="85"/>\n')
for a, L in add.items():
    s, c = re.subn(rf'(<g id="{a}"[^>]*>\n.*?)(</g>)', lambda q: q.group(1) + ''.join(L) + q.group(2), s, count=1, flags=re.S)
    assert c == 1, a
open(P, 'w').write(s)

L = json.load(open('labels.json'))
l = L['labels'][0]
l.pop('arrow', None)
l['note'] = 'exits.json: the exit label compose generates (rid:z0m0>z0n1); beside the Spire, without arrow or leader by feedback spire-no-exit-arrow'
json.dump(L, open('out/labels.json', 'w'), indent=2)
