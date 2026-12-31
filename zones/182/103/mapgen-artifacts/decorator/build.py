# writes the decor of 182/103 into the area groups of out/decor.svg
import re
head = open('decor.svg').read()
g = {'round-platform': [], 'large-terrace': [], 'east-terrace': []}
LM = 'data-layer="landmarks" class="rm-f-paper rm-s-building"'
def flight(a, i, d):
    g[a].append(f'<path id="stairs-{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>')
def st(a, i, name, x, y, k=1):
    ax, ay, w, h = {'tree': (22, 50, 44, 52), 'bush-3': (16, 23, 32, 25), 'tuft': (12, 15, 24, 16)}[name]
    f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
    g[a].append(f'<use id="{i}" data-layer="decorations" href="#rm-{name}" x="{f(x-ax*k)}" y="{f(y-ay*k)}" width="{f(w*k)}" height="{f(h*k)}"/>')
# stairs
flight('round-platform', 'north', ' '.join(f'M933,{y} L955,{y}' for y in range(1040, 1151, 5)))
flight('east-terrace', 'east', ' '.join(f'M{x},1341 L{x},1363' for x in range(1144, 1260, 5)))
flight('large-terrace', 'west', ' '.join(f'M{x},1341 L{x},1363' for x in range(706, 747, 5)))
flight('east-terrace', 'north-east', ' '.join(f'M1445,{y} L1467,{y}' for y in range(1245, 1281, 5)))
# spikes
for n, d in {
    'n': '880,827 871,815 880,802 889,815', 'nw': '826,850 810,848 808,832 825,834',
    'ne': '934,850 950,848 952,832 935,834', 'w': '803,904 791,913 778,904 791,895',
    'e': '957,904 969,913 982,904 969,895', 'sw': '826,958 810,960 808,976 825,974',
    's': '880,981 871,993 880,1006 889,993'}.items():
    g['round-platform'].append(f'<polygon id="spike-{n}" {LM} points="{d}"/>')
# fountain
inner = 'M919,1314 L969,1314 L982,1327 L982,1377 L969,1390 L919,1390 L906,1377 L906,1327 Z'
t = g['large-terrace']
t.append(f'<path id="fountain-water" data-layer="water" class="rm-f-pond" d="{inner}"/>')
t.append(f'<path id="fountain-rim" {LM} fill-rule="evenodd" d="M915,1303 L925,1306 L963,1306 L973,1303 L993,1323 L990,1333 L990,1371 L993,1381 L973,1401 L963,1398 L925,1398 L915,1401 L895,1381 L898,1371 L898,1333 L895,1323 Z {inner}"/>')
for n, sx, sy in (('nw', -1, -1), ('ne', 1, -1), ('se', 1, 1), ('sw', -1, 1)):
    p = lambda dx, dy: f'{944+sx*dx},{1352+sy*dy}'
    t.append(f'<polygon id="fountain-arm-{n}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" points="{p(42,47)} {p(24,29)} {p(29,24)} {p(47,42)}"/>')
t.append(f'<path id="fountain-tower" {LM} d="M933,1341 L955,1341 L955,1346 L961,1346 L961,1358 L955,1358 L955,1363 L933,1363 L933,1358 L927,1358 L927,1346 L933,1346 Z"/>')
t.append('<rect id="fountain-tower-top" data-layer="landmarks" class="rm-s-detail" x="938" y="1347" width="12" height="10"/>')
for i, (x, y) in enumerate(((880, 1288), (1008, 1288), (880, 1416), (1008, 1416)), 1):
    t.append(f'<circle id="brazier-{i}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="4"/>')
# plants
L, E = 'large-terrace', 'east-terrace'
st(L, 'tree-north-west', 'tree', 872, 1268, .9)
st(L, 'tuft-north-west', 'tuft', 828, 1274)
st(L, 'tree-north', 'tree', 912, 1267, .95)
st(L, 'tree-north-east', 'tree', 1033, 1270, .92)
st(L, 'bush-north-east', 'bush-3', 1060, 1273)
st(L, 'tree-east', 'tree', 1046, 1336)
st(L, 'bush-east', 'bush-3', 1021, 1338, .95)
st(L, 'tree-south-west', 'tree', 748, 1521, .95)
st(L, 'tuft-south-west', 'tuft', 706, 1531)
st(E, 'tree-east-rim', 'tree', 1346, 1438, .95)
st(E, 'tuft-east-rim', 'tuft', 1375, 1475)
st(E, 'tree-east-terrace', 'tree', 1415, 1432)
for a, items in g.items():
    head = re.sub(rf'(<g id="{a}"[^>]*>\n)(.*?)(</g>)', lambda m: m[1] + '\n'.join(items) + '\n' + m[3], head, count=1, flags=re.S)
open('out/decor.svg', 'w').write(head)
