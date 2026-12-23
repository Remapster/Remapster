import json
json.dump({"format":"remapster-review-delta/1",
"summary":"Both findings are put right: the two rock columns stand in the tunnels as small closed outlines with the way open round them, and no floor shows between the pit fills and their edges. The changed cells hold nothing new, and the map reads well.",
"notes":{},
"coverage":{
"K-6":"as before: chamber, three pools and clam right, walls join",
"I-7":"walls as before, way open",
"J-7":"wall-15 marks the rock column, the way is open on both sides; pit-1 and pit-2 filled to their edges",
"K-7":"bend as before, way open",
"I-8":"bend as before, walls join",
"J-8":"wall-16 marks the thinner column and ledge-5 ends on it; pit-3 and pit-4 filled to their edges, way between them open",
"K-8":"shelf fronts ledge-5 and ledge-6 right; their free ends run out into sloping rock",
"L-8":"way on east open, fades out",
"I-9":"way on south-west open, fades out"},
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"wall-15 at (1241,877) and wall-16 at (1318,1043) are closed uneven outlines, cut out of the floor and in the place the heights and texture show; the way stays open round both, and ledge-5 ends on wall-16"},
{"id":"F002","status":"fixed","why":"no pale strip shows beside any of the four fills at zoom 5 and closer; the outline in the wall's colour merges with the ledge and wall lines, so the overlap decor-check reports is fine"}]},
open('out/review-delta.json','w'),indent=1)
open('out/notes.md','w').write("""# Review 2, map 173/3

F001 and F002 are fixed, nothing new.

What I am unsure of:

- The thinner column, wall-16 at (1318,1043): the texture, heights and 3D show it, but the walkable data runs over it.
- Where the four open ends lead: no file here says, so the map has no exit labels.

Reports looked at and found fine: decor-check on the four pits (their outline lies on the ledge lines on purpose), the free ends of ledge-5 and ledge-6, the two islands in reach, door _4t1 (a free-standing clam), and the drops left over (coral strands, sloping rock, burrow mouths).
""")
