import json
R='./'
d={"format":"remapster-review-delta/1",
"summary":"The 18 maps fit together. Every passage in passages.json between two maps is open on both, at the same place and width, and the passages to floor without a map are open too. Walls, floor tone and level of detail look as if one hand drew them. One 10 yalm drop on map 7 has no red arrow, though the same drop has one twice on map 12; a low lip has a line on map 9 only.",
"new":[
{"map":"271/7","role":"decorator","cell":"H-9","box":[1015,1066,1097,1110],"ids":["ledge-1"],"severity":"medium","category":"missing","title":"The drop at ledge-1 has no red arrow, the same drops on map 12 have one",
"text":"ledge-1 crosses the whole way that leads to the passage to map 12. East of it the floor is at about -10 yalm, west of it at about -20: people can drop down to the west, not walk up to the east. Without an arrow the line reads as a wall that closes the way between map 7 and map 12. Map 12 has the same 10 yalm drop twice, with the same rope hanging from the edge, and shows a red arrow at both (drop.west-pocket and drop.south). Right is the same here (E-09, Z-01): the stencil rm-one-way across ledge-1 at about 1056,1088, in the size map 12 uses, tail on the east side, head pointing west, clear of the walls."},
{"map":"271/9","role":"cartographer","cell":"H-8","box":[1028,996,1046,1030],"ids":["LEDGE"],"severity":"low","category":"correctness","title":"A low lip has a line here, the same lip on maps 13 and 17 has none",
"text":"This short line stands free in the cave, on a lip of about 1 yalm beside the wall that runs out at both ends. The same piece of cave is on map 13 (near 842,1030) and map 17 (near 844,1160), with the same lip in the height map, and neither draws it. The game map shows no line here either. Right is one way on all three (Z-01): leave out this one line on map 9 and keep the cave wall west of it as it is."}],
"changes":[]}
import re
s=open(R+'maps/9/drawing.svg').read()
c=[]
for i,p in re.findall(r'<path id="([^"]*)"[^>]*? d="([^"]*)"',s):
    n=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p)]
    if n and all(1025<=x<=1050 and 990<=y<=1035 for x,y in n): c.append(i)
print(c); assert len(c)==1
d['new'][1]['ids']=c
json.dump(d,open(R+'out/review-delta.json','w'),indent=1)
open(R+'out/report.md','w').write("""# Zone review r0, zone 271

All 18 maps looked at whole beside the game map, and every passage in `passages.json` from both sides, also laid over each other. Two findings: map 7 (medium, decorator), map 9 (low, cartographer).

## Unsure of

- **Ropes at the drops.** A rope hangs at the drop on map 7 and at both drops on map 12. If people can climb it, the drops are not one way, and the red arrows on map 12 would be wrong too. The data does not say. I judged by the 10 yalm height; the three must be alike in any case.
- **Map 9, the low lip.** It is about 1 yalm, the limit for a line (W-05). I took maps 13 and 17 and the game map as the measure. Drawing it on all three would also be alike.
- **Map 4, east end (about 1236,795).** The game map lets this way fade out at about 1180,835. Our map draws it on to a closed end. The floor and the 3D view end there in rock, and `passages.json` has no passage, so I raised nothing. A warp there would not show in the data I have.
- **Map 4, same way.** The floor changes tone in a visible step at about 1193,803, where the way climbs. It is a small blemish inside one map, so it is no finding here.
- **Map 18** meets no other map in `passages.json`, and neither the floor nor the game map shows a way out. People must get there by a warp.
""")
