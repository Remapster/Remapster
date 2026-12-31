import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='mud-tint':
        e['text']=e['text'].replace('leaves the bridges, the ramp and all islets free','leaves the bridges, all islets, the ramp in F-9 and the four stone ramps up to the grass (floor-47 to floor-50) free')
    if e['id']=='ways-down-are-ramps':
        e['text']=e['text'].split(' The way at (1476, 1043)')[0]+' The way at L-8 has one step across it, not a flight: that is ledge-1, with the red arrow (F-08: a ramp stays plain floor).'
h.append({"id":"arrow-l8","for":["reviewer"],"text":"The red arrow of remark one-way-l8 crosses ledge-1 with its middle at (1475,1043), as the remark says, in the smallest size, 0.3. The way is widest to the east of that spot, so the arrow stands a little left of its middle: the red keeps about 1 px from the west dashes and more from the east ones, and its light border just meets the west dashes. The cartographer's entry stairs-l8-drop names (1477,1043); I followed the remark, as it marks the spot where people get over. E-09 also wants a red arrow on the map people leave from, 147/15; I cannot see that map here.","applies_to":{"box":[1462,1024,1492,1064]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Beadeaux, map 147/1: decorator, r0 of the regeneration

There were no findings, and one remark.

**Remark one-way-l8: done**
- A small red one-way arrow stands in the covered way at L-8, across the step, with its middle at (1475, 1043). It points south and has the smallest size, 0.3.

**Changed with the floorplan**
- The green of the mud leaves the four new stone ramps up to the grass free: two in J-7, one in K-7, one in E-10. It is made anew from the drawn mud floor, in the same way as before.

**Unchanged**
- The five furnace huts, the exit label Pashhow Marshlands and its arrow, and the four ways down to map 147/15, which are smooth earth ramps without stair lines.

**Unsure**
- The arrow is about 1 px from the west dashes, and its light border just meets them. Two px to the east it would have more room, but the remark gives the exact spot.
- Map 147/15 may need the same arrow at its end of this way (E-09). I cannot see that map from here.
- People can drop from the grass into the mud along most banks. I drew no arrows there, as the data finds a way back up from those drops.
- As before: the mud has no colour class of its own (I use `rm-f-pond`), its green ends in a straight edge at the west exit, and pale or dark hairlines of about 1 px stay along some banks. The last two are compose's part, F005 and F007.
- As before: the furnace huts are not on the game map, and the game map prints "Pashhow Swamp" where the label has the zone's name from `exits.json`.
''')
