import json
L = json.load(open('labels.json')) if json.load(open('labels.json')).get('labels') else json.load(open('scratch/labels0.json'))
by = {l['id'].split(':')[-1]: l for l in L['labels']}
def ex(k, angle, gap, length, off, align, valign='middle', wrap=320, why=''):
    l = by[k]; l['arrow'] = dict(angle=angle, gap=gap, length=length)
    l['label'].update(offset=off, align=align, valign=valign, wrap=wrap)
    l['note'] = l['note'].split('; ')[0] + ('; ' + why if why else '')
ex('z2t0', 180., 40, 72, [-128, 0], 'right', why='gamemap: printed at (560, 896), arrow to the west')
ex('z2t4', 180., 56, 72, [-144, 0], 'right', why='gamemap: printed at (560, 1160), arrow to the west')
ex('z2ta', 295., 22, 56, [54, -60], 'left', 'middle')
ex('z2t6', 90., 72, 72, [0, 176], 'center', 'top', 360, 'wrapped, so that it keeps clear of the other exit to the same zone')
ex('z2t8', 90., 30, 72, [0, 136], 'center', 'top', 360, 'wrapped, so that it keeps clear of the other exit to the same zone')
ex('z2t2', 250., 40, 34, [-88, -96], 'center', 'bottom', 250, 'the arrow follows the drawn road')
L['labels'] += [
 {"id": "place.san-doria", "type": "place", "anchor": {"map": [760, 574]},
  "label": {"text": "The Kingdom of San d'Oria", "wrap": 260, "offset": [-132, -90], "align": "right", "valign": "middle"},
  "leader": {"points": [[-90, -90]], "shape": "elbow", "start": "none"},
  "note": "gamemap: printed at (350, 484), with a leader to the city; two lines as there"},
 {"id": "water.cheval-river", "type": "water_name", "anchor": {"map": [1168, 1284]},
  "label": {"text": "Cheval River", "offset": [334, -116], "align": "center", "valign": "middle"},
  "leader": {"points": [], "shape": "straight", "start": "none"},
  "note": "gamemap: printed at (1420, 1540), with a leader to the river; position from water-names.json; the leader is kept, as the name stands 240 px from the water"}]
json.dump(L, open('out/labels.json', 'w'), indent=1)
