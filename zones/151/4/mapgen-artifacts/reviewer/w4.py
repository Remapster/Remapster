import json
d={"format":"remapster-review-delta/1",
"summary":"The terrace edge now runs over the passage as one curve, so the way under the terrace reads right, and the buttresses under both long ramps are drawn where the heights show them. The map is right and can be used. Only a low finding for compose is left: the north corridor's open end does not fade like the east one.",
"notes":{},"coverage":{
"G-5":"the west buttresses follow the lower height map, bays between them open; the islands reach lists are their solid insides, fine",
"H-5":"terrace edge closed over the dashed passage, a door report on _479 is expected; east buttresses mirror the west; the north end still has no thin sides",
"G-6":"west buttress nearest the bridge ends clear of the ramp foot; ramp, bridge and nests unchanged and clean",
"H-6":"bridge sides meet the terrace edge and the platform; east buttress clear of the ramp foot; the rest unchanged and clean",
"G-7":"unchanged, north-west room and its passage clean",
"H-7":"unchanged, trap room, its mark and label, hall and north-east room clean"},
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"ledge-tec48e is one solid curve across x 986 to 998 at y 697, the passage under it stays dashed and the bridge's sides end at it"},
{"id":"F002","status":"fixed","why":"three buttresses under each long ramp, joined to its ledge; on the west they lie on the rock in the lower heights and texture, the east mirrors them, and the bays are open"},
{"id":"F003","status":"open","why":"compose has not changed it: both walls still stop square at y 588 and no thin sides run over floor-2"}]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/notes.md","w").write("""# Review 2, map 151/4: what I am unsure of

- The bay between the terrace's buttress and the next one is only about 2 px wide at its mouth, on both sides. The gap is narrow in the data too, so I raised nothing.
- Channels south of the middle platform: the data calls them water, the pictures show dark pits. I left the water as drawn.
- The north corridor's end (F003) is for compose, so it does not send the map back.
""")
