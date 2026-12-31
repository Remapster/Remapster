import json
from PIL import Image
im=Image.open('preview/map.png').convert('RGB'); print(im.size)
k=im.size[0]/2048
g=lambda x,y:im.getpixel((int(x*k),int(y*k)))
V=[(960,736),(1344,864),(832,992),(832,1120),(960,1120),(1088,1120)]
H=[(896,800),(896,928),(1152,928),(1280,928),(640,1056),(768,1056),(1152,1056),(1280,1056),(1024,1312),(1152,1312)]
for x,y in V:
  for s in(-12,12): print('V',x,y,s,{g(x+s,y+d) for d in range(-11,12)})
for x,y in H:
  for s in(-12,12): print('H',x,y,s,{g(x+d,y+s) for d in range(-11,12)})
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='south-room-stairs-drawn']
for e in h:
  if e['id']=='beds-as-water': e['text']+=" At the 15 places of channels-run-on-beside-the-ways and at the gate of the south room (1088 1120) it goes on through the strips on both sides of the walkway, so the basins join there. The game map closes the channel at these places; the difference is meant."
h.append({"id":"south-stairs-left-out","for":["reviewer"],"applies_to":{"box":[1240,1168,1320,1200]},"text":"South-stairs-out: the six stair lines are gone, and there is no name, arrow or water east of the closing wall at x 1248. The game map and the texture show a piece with steps there; leaving it out is meant. This replaces south-room-stairs-drawn."})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 259/5, round r0 (regeneration ticket, #1015)

## Remark

- south-stairs-out: done. The six stair lines in the corridor east of the south room are gone. The cartographer's wall closes the corridor at x 1248; nothing of mine lies behind it, no name and no arrow.

## Changed with the new floorplan

- Water: it now goes on through the strips beside the walkway at the 15 places of the cartographer's remark channels-run-on-beside-the-ways, and at the gate between the middle hall and the south room (1088, 1120). The basins join there.
- South room: its water fits the new outline and is otherwise unchanged. Its gate is an open walkway with no bars, as on the game map.

## Unchanged

- The four round gates at the passages, and the water of the halls.
- Labels: none. The game map prints no names and there are no exits.
- No stairs are left on the map: the other slopes are plank ramps.

## Unsure

- The beds are dry stone in the 3D view; only small spots beside some gates have water in the data. I followed the game map and the river colour.
- The gate of the south room is not in the list of channels-run-on-beside-the-ways. I filled its strips because the cartographer drew them open like the others.
- decor-check reports the eight halves of the gate bars on the halls' end walls. They lie there on purpose.
''')
