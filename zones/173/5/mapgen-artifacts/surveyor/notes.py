import json
p='out/handoff.json'; h=json.load(open(p)); d={e['id']:e for e in h}
d['rock-bridge']['text']="A rock bridge carries the north-south tunnel over the cavern, about 5 yalms (h 4.6 to 5.0) over the cavern floor (h -1.4). The cavern goes on under it, with headroom. Trim tunnel shows the bridge, trim cavern the floor below. It is piece P2 of level 1 in the brief: plain floor on the upper level with solid edges, the cavern's walls dashed under it (F-07). In the top view the bridge has nearly the colour of the floor, but the wall preview traces both edges. The game map draws the tunnel straight through the cavern."
d['cavern-east-line']['text']="The line of trim cavern that closes its east end (near x 300, y 284 to 298) is no wall: the picture ends there because the floor climbs out of the trim. The floor goes on without a break into the hall to the east; trim tunnel shows it."
d['wall-holes-cavern']['text']="The narrow black spikes round the west part of the cavern are small dark holes high in the sheer rock wall (floor h about 5 to 9, the cavern floor is near 0). Seen in 3D, nobody can get up to them, and the game map does not draw them. They are now marked as no floor: draw nothing for them, and no hole or pit either. They still show in the picture of trim tunnel; one near (240, 321) also shows in the wall preview, without a line."
d['wall-holes-south']['text']="The same dark holes high in the wall of the south-west chamber (floor h about 8 to 17, the chamber floor is near 5). Now marked as no floor as well: draw nothing for them. One near (218, 345) still shows in the wall preview, without a line."
s=d['shelf-fungi']; s['id']='wall-shells'; s['text']="The pale discs along the cavern walls are giant clam shells growing out of the rock (the last run called them shelf fungi, id shelf-fungi). They are marked as no floor; the higher ones are cut away, some low ones still show."
d['pools']['text']="The dark patches on the floor are water, not holes or pits: seen in 3D they are shallow dark pools. The game map draws the two in the north-west and north rooms, near (194, 199) and (238, 185), in green, and one at the west end of the south-west chamber. The brief says 'no water' for most of them, but the pictures show pools."
x=d['south-exit']; x['text']="The passage to map 173/2. The tunnel ends in a straight cut at y 368: the edge of this map's data, not a wall, though the wall preview draws a line across it. The way goes on beyond, and the game map leaves it open too."
h.append({"id":"clam-south","for":["cartographer","decorator","reviewer"],"applies_to":{"box":[222,352,232,360]},"text":"The small round object near (227, 356) is a giant blue clam standing on the floor. The brief's door _4t3 lies on it: there is no doorway or wall here. The floor runs on under it."})
h.append({"id":"missing-wall-lines","for":["cartographer"],"applies_to":{"box":[170,164,264,214]},"text":"In the wall preview two tunnel walls have no line although the rock wall is there: the east side of the way near (173, 178) and the west side near (259, 203). The walls round the two pool corners, near (199, 194) and (234, 189), are broken as well. Take them from the pictures."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# 173/5 Korroloka Tunnel, r0 of the regeneration for the style guide of 2026-12-23

## Trims
- **tunnel**: the whole cave, roof cut 3 yalms over the floor. It shows the rock bridge that carries the tunnel over the cavern. The floor hidden under the bridge is excluded here; trim cavern shows it.
- **cavern**: the cavern floor with the bridge cut away. Scraps of higher tunnels are dropped.

Two trims, because the bridge lies about 5 yalms over floor one can walk on.

## Changed in this run
- The small dark holes high in the walls of the cavern and the south-west chamber are now `notfloor` (two boxes with heights, in trim tunnel). The last run left them in the count because it was not sure. In 3D they are small openings in sheer rock, about 4 to 7 yalms and more over the floor. Nothing is removed from the pictures. The false wall lines round them are gone from the preview: 11 lines in trim tunnel, 23 before.
- The "shelf fungi" of the last run are giant clam shells. Only the words changed; they were `notfloor` already.
- What is removed is the same as before.

Cover passes: tunnel 99.2%, cavern 99.9%, all floor 99.3%. No floor patch of 20 square map units or more is missing. What stays hidden is thin strips under leaning walls. Tracing settings are the defaults.

## Remarks and findings
No remarks, and no open findings for the surveyor. F001 and F002 (cartographer) and F003 (compose) from the last run are for those roles.

## Unsure
- The holes are judged out of reach from 3D pictures and heights. The style guide does not name such holes; they are treated like the hilltops nobody can reach.
- The box over the cavern walls also takes scraps of rock more than 3 yalms up out of the count. They look like wall, not ways.
- Past the zone line to Western Altepa Desert the rock tunnel goes on to (95, 92). It is left in the trim; the game map does not draw it.
''')
