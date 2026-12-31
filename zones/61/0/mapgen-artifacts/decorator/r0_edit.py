import json

d = open('out/decor.svg').read()


def sub(old, new):
    global d
    assert d.count(old) == 1, (d.count(old), old[:60])
    d = d.replace(old, new)


# the slope of Vozold ends above the covered way
a = d.index('M447.8,890.9 L446.2,894.8 L443.9,900.3')
b = d.index('Z', a) + 1
d = d[:a] + ('M447.8,890.9 L446.2,894.8 L444.2,899.6 L442.6,902.6 L443.0,902.8 '
             'L445.8,899.8 L448.3,895.6 L449.7,891.6 Z') + d[b:]
K = 0.3
new = ''
for i, X, Y, r in (('one-way.c7', 437, 911, 180), ('one-way.j8', 1290, 978, 10)):
    new += (f'<use id="{i}" href="#rm-one-way" data-layer="decorations" x="{X-44*K:.1f}" y="{Y-21*K:.1f}" '
            f'width="{112*K:.1f}" height="{40*K:.1f}" transform="rotate({r} {X} {Y})"/>\n')
sub('<g id="tunnels" data-name="Tunnels">\n', '<g id="tunnels" data-name="Tunnels">\n' + new)
sub('M551,1264 L578,1264 L572,1257 L593,1265 L572,1273 L578,1266 L551,1266 Z',
    'M546,1264 L571,1264 L565,1257 L586,1265 L565,1273 L571,1266 L546,1266 Z')
open('out/decor.svg', 'w').write(d)

L = json.load(open('out/labels.json'))
by = {x['id'].split(':')[-1]: x for x in L['labels']}


def mv(k, offset, note, anchor=None, angle=None, length=None):
    x = by[k]
    x['label']['offset'] = offset
    if anchor:
        x['anchor']['map'] = anchor
    if angle is not None:
        x['arrow']['angle'] = angle
    if length is not None:
        x['arrow']['length'] = length
    x['note'] += '; ' + note


mv('z1p4', [-149, 119], 'moved 49 px right, clear of the name of z1p8')
mv('z1p6', [-188, 61], 'moved 8 px up, so that the map number clears the grid line')
mv('z1p8', [27, 55], 'moved up and right, between two grid lines and clear of the number of z1pe',
   [799, 1227], 90.0, 27.0)
mv('z1pa', [-44, -198], 'moved up beside the volcano: name and number do not fit between its foot and the grid line',
   [814, 742], 254.9, 160.8)
mv('z1pc', [30, -129], 'moved down and right, between two grid lines', None, 288.8, 91.3)
mv('z1pe', [99, 56], 'moved 7 px left, so that the map numbers clear the name of z1p8')
n = by['z1pi']['note'].split('; ')
by['z1pi']['note'] = '; '.join(dict.fromkeys(n))
L['labels'].append({
    'id': 'region.lebros-cavern', 'type': 'region', 'anchor': {'map': [1488, 592]},
    'label': {'text': 'Lebros Cavern', 'align': 'center', 'valign': 'middle', 'offset': [0, 0]},
    'note': 'feedback: lebros-cavern-name'})
json.dump(L, open('out/labels.json', 'w'), indent=2, ensure_ascii=False)
