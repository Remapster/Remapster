import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='arch-south-leg': e['text']="The closed outline at I-6 to I-7 is the rock foot of the arch's south leg, with no floor inside and no hole. The arch body (floor-5) ends on its north side."
    if e['id']=='south-east-tunnel-end': e['text']="The south-east tunnel ends at (1516, 1411) with no exit in the data and nothing behind it, so a solid wall line (wall-5) closes it. If it leads somewhere in the game, take out wall-5 and add the exit."
h.append({"id":"rock-arch-body","for":["decorator","reviewer"],"text":"The rock arch over the arena is now one piece on floor-L1 (floor-5) with its four edges as pale walls (wall-6 to wall-9). The decorator's lines arch.north-west, arch.north-east, arch.south-east and arch.south-west now double these edges: please remove them. Nobody walks on the arch, and people walk under all of it; the arena's floor goes on below. It is natural rock, but has the class rm-f-floor_built on purpose: compose gives it no height tone, as the trim cuts the arch away, and in rm-f-floor_field it looks the same as the floor below.","applies_to":{"box":[990,660,1156,850]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"The arch is one piece on floor-L1 (floor-5) with its four edges as walls with data-unreached (wall-6 to wall-9), measured from a view straight down against the trimmed picture. It ends at the cliffs and on wall-t93c13, the arena's floor goes on under it, and it covers no wall, so nothing is on walls-hidden. One departure from F-01: in the class for natural ground the piece came out the same colour as the arena, because compose gives it no height tone, and the four pockets stayed. It therefore has rm-f-floor_built, which is lighter, though it is rock. In the preview it reads as one body over the arena and not as a wall. If the class is not acceptable, compose needs a way to give this piece its height. The decorator's four arch lines are named for removal in the handoff.","changed":["floor-5","wall-6","wall-7","wall-8","wall-9"]},
{"id":"F002","reply":"fixed","text":"wall-5 is now rm-s-wall from (1499,1411) to (1532,1411); the two sides stay dashed.","changed":["wall-5"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r0\n\nNo remarks and no findings were open, and there","round r1\n\nThere are no remarks from the editors, and there")
r=r.replace("## Drawn\n","""## This round
- F001: the rock arch is drawn as one lighter piece over the arena, with pale edges; the floor goes on under it. It has the colour of laid floor although it is rock, because the natural colour made it look the same as the ground below.
- F002: the end of the south-east tunnel is a solid wall line.

## Drawn
""").replace("## Unsure\n","## Unsure\n- The colour of the arch: right for reading the map, but against the letter of F-01.\n")
open('out/report.md','w').write(r)
