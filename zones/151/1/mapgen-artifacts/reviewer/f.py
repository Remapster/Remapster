import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is complete and matches the data and the game's map: the way in, the great hall, the ring and all corridors are open and joined, and the exit is named. Only two blemishes are left: the rocks in the hall read as hollow rings, and three corridors that lead on stop with a hard edge."
d['new']=[
{"agent":"decorator","cell":"H-8/a2","box":[938,1003,1041,1104],"ids":["wall-8","wall-9","wall-10","wall-11","wall-td1cc6","wall-teba81"],"severity":"low","category":"readability","title":"The rocks in the great hall read as hollow rings",
"text":"The six closed outlines in the hall show plain floor colour inside, so they look like small rings or pits. The height map and the 3D view show solid rock pillars and two lower rocks. Right would be a flat rm-f-rock shape inside each of the six outlines, kept within the wall line; the outlines stay as they are. Also in: G-8, G-9, H-9."},
{"agent":"compose","cell":"I-10/c3","box":[1130,1304,1154,1320],"ids":["wall-t0edff","wall-tf47f5","wall-t80e03","wall-tb0b4b","wall-tb7faf","wall-t06b44"],"severity":"low","category":"design","title":"Corridors that lead on end with a hard edge",
"text":"The three corridors that go on to other maps of the castle, ending at (1152,1312), (896,864) and (1280,992), stop at full wall strength with the floor cut straight. The game's map fades all three, as this map does at the zone exit. Right would be the same fade over the last stretch; the ends stay open. Also in: G-7, J-8."}]
json.dump(d,open(p,'w'),indent=1)
open('out/notes.md','w').write("""# Review 1, map 151/1

- The six rocks and the two statues in the great hall and the statue room are not on the game's map. I kept them: the heights and the 3D view show them, and people walk round them.
- The rock platform under the statue in the middle west arch has no outline. It is walked over from the arch; how steep its front is towards the hall I judged from the height map only.
- Nothing names the three corridors that lead on. No file here says which map each goes to; someone who knows the castle could add it.
- Report lines judged and not raised: the six reach islands are the solid rocks; the doors without a line stand in open passages; the drops left are thin fire stands, the bases of wall pillars and door lintels.
""")
