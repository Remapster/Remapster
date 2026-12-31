import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='ramp-shelves':
        e['text']="Low rock shelves lie along the sides of the ramps into the north hall, short broken steps of 1.0 to 1.8 yalm. They have no line, as the remark ramp-rock-shoulders asks; svgq finish still lists some as drops. The three blocks of rock at the ramp mouths are now behind the wall, also at H-6, where the game map has no such bulge."
h+=[{"id":"free-rocks","for":["decorator","reviewer"],"text":"Two rocks stand free in the south hall and have a closed outline with bare paper inside (W-08), though the game map leaves them out and walkable.geojson has floor over them. They are about 25 px across and 3.5 to 4 yalm over the hall floor, with a short steep face of about 1.2 yalm on the side of the near wall. They are rock, no pits: no mark and no fill.","applies_to":{"box":[1010,1000,1230,1047]}},
{"id":"low-mounds","for":["reviewer"],"text":"Three smaller rocks have no outline: at (1107,1033) and (1133,1014), about 12 by 17 px, up to 1.9 yalm high with a step of under 1 yalm on one side, and at (1268,1156), about 10 px and 1 to 1.5 yalm high. I take them for low mounds people can walk over (W-08).","applies_to":{"box":[1100,1005,1275,1162]}}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Kuftal Tunnel, map 174/16: cartographer, r0

One remark, no findings. The run is for the new rule W-08 (rocks that stand free in a cave).

## Done
- **ramp-rock-shoulders**: the wall runs round the block of rock at the mouth of all three ramps (I-7, H-7, H-6), along the points of the remark, and the floor's edge with it. The ramps stay open; the low shelves have no line.
- **W-08**: two rocks in the south hall, at (1025, 1035) in H-8 and (1215, 1013) in I-8, have a closed outline with bare paper inside. They are about 25 px across and 3.5 to 4 yalm over the hall floor. The outline follows the foot of the rock, with its low apron.
- The rest of the drawing is as it was.

## Left out on purpose
- Three smaller rocks, at (1107, 1033), (1133, 1014) and (1268, 1156): under 2 yalm high, so taken for low mounds people can walk over.
- The four narrow slots at the ends of the west chamber: the wall runs across them.
- The low rock shelves: `svgq finish` still lists 10 short drops of 1.2 to 1.8 yalm in the cave. Lint, reach and doors are OK.
- The water listed at the pit: the pictures and the 3D views show none.

## Unsure
- The two outlined rocks: on the side of the near wall their face is only about 1.2 yalm, a little steeper than people can walk by the height map. Nobody has tried it in the game. If people can walk up there, they are still 3.5 yalm blocks from the hall.
- The first two smaller rocks: over 10 px across, so an editor may want them outlined too.
- Pit or hole: the data has no floor below the shaft in the north-east, so it is a pit. If players can drop in and come out elsewhere, it should be a hole.
''')
