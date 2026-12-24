"""Writes out/labels.json from the exit labels placed at the start and the names of the game map."""
import json
L = json.load(open('scratch/labels.start.json'))
by = {l['id'].split(':')[1]: l for l in L['labels']}

def ex(k, gap, length, offset, align, valign, wrap, note):
    l = by[k]
    l['arrow'].update(gap=gap, length=length)
    l['label'].update(offset=offset, align=align, valign=valign, wrap=wrap)
    l['note'] = l['note'] + '; ' + note

ex('z2y6', 40, 80, [0, -140], 'center', 'bottom', 320, 'gamemap: printed at (576, 622)')
ex('z2y4', 44, 72, [0, 136], 'center', 'top', 320, 'gamemap: printed at (700, 1738)')
ex('z2y2', 44, 72, [0, 136], 'center', 'top', 320, 'gamemap: printed at (1046, 1598)')
ex('z2y8', 36, 72, [108, -81], 'left', 'middle', 400, 'the game map prints no name here')
ex('z2yc', 32, 72, [112, -22], 'left', 'middle', 400, 'the game map prints no name here; one label for z2yc and z2ye, 102 px apart (E-05)')
by['z2ya']['anchor']['map'] = [430, 1098]
ex('z2ya', 8, 56, [-68, 38], 'right', 'middle', 320, 'the game map prints no name here; anchored at the end of its drawn road, so that the arrow starts there (E-05)')
ex('z2y0', 36, 92, [0, 153], 'center', 'top', 320, 'gamemap prints The Republic of BASTOK here, the nation header; the exit takes its zone name')

def add(id, type, text, at, off, note, leader=None, align='center', **k):
    d = {'id': id, 'type': type, 'anchor': {'map': at}, 'label': {'text': text, 'offset': off, 'align': align, 'valign': 'middle', **k}, 'note': note}
    if leader: d['leader'] = leader
    L['labels'].append(d)

add('water.zeikt', 'water_name', 'Zeikt Creek', [412, 1043], [-138, -37], 'gamemap: printed at (274, 1006)')
add('water.obere', 'water_name', 'Obere Creek', [1264, 1190], [-44, 48], 'gamemap: printed at (1220, 1238)')
add('place.outpost', 'building', 'Outpost', [516, 1272], [-120, -79], 'gamemap: printed at (328, 1193)',
    {'points': [[-79, -79]], 'shape': 'straight', 'start': 'none'}, align='right')
add('water.drachenfall', 'water_name', 'Drachenfall', [822, 938], [50, -308], 'gamemap: printed at (875, 630)',
    {'points': [[48, -48]], 'shape': 'straight', 'start': 'none'})
add('relief.zegham', 'door', 'Zegham Hill', [1226, 901], [0, 0],
    'gamemap: printed at (1204, 918). Wrapped and in the smaller type door: the ledges of the terraces, which the game map leaves out, leave no more room on the hilltop', wrap=96)
json.dump(L, open('out/labels.json', 'w'), indent=1)
