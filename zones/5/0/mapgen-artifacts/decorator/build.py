"""Write this map's decor and labels from one list, so that positions are easy to shift. Run: ./mgpy scratch/build.py"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SIZE = {'mountain': (120, 80, 60, 78), 'hill': (36, 34, 18, 32), 'one-way': (112, 40, 44, 21)}

# id, area, stencil, anchor x, anchor y, scale, mirrored
STENCILS = [
    ('mountain-north-1', 'north-field', 'mountain', 958, 704, 0.9, 0),
    ('mountain-north-2', 'north-field', 'mountain', 948, 640, 1.0, 1),
    ('mountain-northeast-1', 'north-field', 'mountain', 1404, 668, 1.05, 0),
    ('mountain-northeast-2', 'north-field', 'mountain', 1350, 632, 0.92, 1),
    ('mountain-east-1', 'east-field', 'mountain', 1528, 902, 1.0, 1),
    ('mountain-east-2', 'east-field', 'mountain', 1592, 958, 0.92, 0),
    ('mountain-east-3', 'east-field', 'mountain', 1384, 1085, 0.92, 0),
    ('mountain-northwest-1', 'western-fields', 'mountain', 664, 940, 1.1, 0),
    ('mountain-northwest-2', 'western-fields', 'mountain', 588, 972, 1.0, 1),
    ('mountain-northwest-3', 'western-fields', 'mountain', 722, 982, 0.92, 1),
    ('hill-saddle-1', 'western-fields', 'hill', 880, 1040, 1.1, 0),
    ('hill-saddle-2', 'western-fields', 'hill', 864, 1060, 0.95, 1),
    ('hill-saddle-3', 'western-fields', 'hill', 896, 1060, 1.0, 0),
    ('mountain-ridge-1', 'western-fields', 'mountain', 654, 1328, 1.0, 1),
    ('mountain-ridge-2', 'western-fields', 'mountain', 604, 1358, 1.05, 0),
    ('mountain-pinnacle-1', 'pinnacle-tunnels', 'mountain', 1104, 826, 1.0, 0),
    ('mountain-pinnacle-2', 'pinnacle-tunnels', 'mountain', 1254, 828, 1.0, 0),
    ('mountain-pinnacle-3', 'pinnacle-tunnels', 'mountain', 1180, 831, 0.9, 1),
    ('mountain-centre-1', 'south-tunnel', 'mountain', 1000, 1280, 0.92, 0),
    ('mountain-south-1', 'south-tunnel', 'mountain', 1074, 1318, 0.9, 1),
    ('mountain-south-2', 'south-tunnel', 'mountain', 1034, 1344, 0.95, 0),
    ('fall-west', 'western-fields', 'one-way', 684, 1058, 1.0, 180),
    ('fall-south', 'western-fields', 'one-way', 833, 1235, 1.0, 90),
]

out = {}
for i, area, st, x, y, k, turn in STENCILS:
    w, h, ax, ay = SIZE[st]
    w, h, ax, ay = (round(v * k, 1) for v in (w, h, ax, ay))
    t = ''
    if st == 'one-way':
        t = f' transform="rotate({turn} {x} {y})"'
    elif turn:
        t = f' transform="translate({2 * x} 0) scale(-1 1)"'
    out.setdefault(area, []).append((y, f'<use id="{i}" data-layer="decorations" href="#rm-{st}" x="{round(x - ax, 1)}" '
                                        f'y="{round(y - ay, 1)}" width="{w}" height="{h}"{t}/>'))
svg = (ROOT / 'decor.svg').read_text(encoding='utf-8')
svg = re.sub(r'<use id=[^>]*/>\n', '', svg)   # from round r1 on the placed file holds this script's own shapes
for area, items in out.items():
    body = '\n'.join(s for _, s in sorted(items))
    svg, n = re.subn(rf'(<g id="{area}"[^>]*>)\n', lambda m: m[1] + '\n' + body + '\n', svg)
    assert n == 1, area
(ROOT / 'out/decor.svg').write_text(svg, encoding='utf-8')

# exit id: arrow anchor, angle, gap, length, label point, align, valign, why
EXITS = {
    'z056': ((1072, 705.4), 112, 54, 68, (991, 878), 'the mountains keep their place, so the name stands south-west of the arrow'),
    'z058': ((1103, 884), 300, 4, 30, (1211, 880), 'anchor at the end of the drawn way (1103, 884), so that the arrow starts there; it serves z05c too'),
    'z054': ((1360.12, 899.16), 112, 56, 40, (1228, 1023), 'the mountain south of the field keeps its place'),
    'z052': ((1312.08, 1103.92), 176, 36, 44, (1185, 1162), 'below the arrow, clear of the tunnel to the west'),
    'z05a': ((880, 1078), 27, 7, 40, (1004, 1156), 'anchor at the open end of the way past the exit (880, 1078), so that the arrow starts there'),
    'z050': ((784.04, 1540.52), 90, 36, 84, (784, 1700), 'under the arrow, near where the game map prints it'),
}
data = json.loads((ROOT / 'labels.json').read_text(encoding='utf-8'))
base = json.loads((ROOT / 'exits.json').read_text(encoding='utf-8'))['exits']
labels = []
for e in [b for b in base if 'label' in b]:
    key = e['id'].split(':')[1]
    a, ang, gap, ln, (lx, ly), why = EXITS[key]
    lab = {k: v for k, v in e.items() if k != 'source'}
    lab['anchor'] = {'map': list(a)}
    lab['arrow'] = {'angle': float(ang), 'gap': gap, 'length': ln}
    lab['label'] = {**e['label'], 'align': 'center', 'valign': 'middle', 'offset': [round(lx - a[0], 1), round(ly - a[1], 1)]}
    lab['note'] = f'exits.json: the zone name; {why}'
    labels.append(lab)
labels.append({
    'id': 'relief.thousandfall-ridge', 'type': 'relief_name', 'anchor': {'map': [832, 1151]},
    'label': {'text': 'Thousandfall Ridge', 'offset': [530 - 832, 85], 'align': 'right', 'valign': 'middle'},
    'leader': {'points': [[-123, 85]], 'shape': 'elbow', 'start': 'dot', 'attach': 'right'},
    'note': 'gamemap: printed at (400, 1225); one line, as the grid line y=1216 runs through the two lines there'})
data['labels'] = labels
(ROOT / 'out/labels.json').write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
