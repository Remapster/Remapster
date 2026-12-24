import json
d=json.load(open('out/labels.json'))
P={'z5o0':([736,1408],90,80,92,[54,136],'gamemap: printed at (1021, 1544), beside the arrow'),
'z5o8':([1440,800],270,12,64,[34,-32],'exits: Cloister of Frost; not on the game map. The anchor is the end of the drawn road, which turns north'),
'z5o4':([1472,1168],270,12,64,[34,-32],"exits: Qu'Bia Arena; not on the game map. The anchor is the end of the drawn road, which turns north"),
'z5o2':([1450,992],0,12,64,[106,0],"exits: Qu'Bia Arena; not on the game map. The anchor is the end of the drawn road")}
for l in d['labels']:
    a,ang,g,n,o,note=P[l['id'].split(':')[1]]
    l['anchor']['map']=a; l['arrow']={'angle':ang,'gap':g,'length':n}
    l['label'].update(offset=o,align='left',valign='middle',wrap=480); l['note']=note
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"steps-not-ramps","for":["cartographer","reviewer"],"text":"The long sloping ways between the heights 16, 24 and 32 are real flights of steps in the 3D view, so they have stair lines. The game map has only thin lines at their ends. The way to Beaucedine Glacier has them only up to where its walls begin to fade, though the steps go on.","applies_to":{"box":[832,729,1216,1467]}},
{"id":"eighth-basin-water","for":["reviewer"],"text":"The basin at the north-western hall has the same water as the other seven, as the data has it. The game map does not show this one.","applies_to":{"box":[780,844,811,875]}},
{"id":"exits-not-on-game-map","for":["reviewer"],"text":"The game map names only Beaucedine Glacier. Cloister of Frost and the two Qu'Bia Arena labels come from exits.json. The roads of z5o8 and z5o4 turn north past the zone line, so their arrows point north from the drawn end, not east as exits.json has them. The two exits to Qu'Bia Arena are over 160 px apart, so each has its label.","applies_to":{"box":[1417,700,1830,1210]}}
],open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Report, 204/1, r0

No remarks and no findings this round.

- Water: the eight sunken basins, in the green of ponds, as the game map has it.
- Landmark: the fountain of the great hall, a basin with four points and a spout, with the thin ring the game map draws round it. Its shape is from the height map, its water from the game map.
- Stairs: the two stair rooms, and the six long ways between the heights 16, 24 and 32. The 3D view shows real steps on those.
- Labels: Beaucedine Glacier where the game map prints it; Cloister of Frost and Qu'Bia Arena (twice) from exits.json. The game map prints no other name.

## Unsure

- The eighth basin, at (795, 859), has water in the data but is not on the game map.
- The arrows of Cloister of Frost and the southern Qu'Bia Arena point north, the way the drawn road ends; exits.json says east.
- The stair lines on the way to Beaucedine Glacier stop where its walls begin to fade, because the lines themselves do not fade.
""")
