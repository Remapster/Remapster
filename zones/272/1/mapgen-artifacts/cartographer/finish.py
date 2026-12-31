import json
p='out/drawing.svg'; s=open(p).read()
a='753,1128 L747,1134 L741,1132 L742,1142'; assert s.count(a)==2
open(p,'w').write(s.replace(a,'753,1128 L747,1134 L742,1142'))
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='clefts':
        e['text']="The narrow clefts round the three western halls and in two tunnels, at (863,867) and (991,931), are left out on purpose (W-07), though the game map draws them as spikes: nobody can enter them. The walls run straight across their mouths. A known difference from the game map and the texture."
    if e['id']=='fall':
        e['text']="The line across the south end of the stream is the ledge of the waterfall, from about 18 down to -4 yalms. Below it wall-110 parts the lower pool on its west side from the narrow gully on its east side, as on the game map. Both hold water, and nobody walks in the gully. Decorator: the water of the lower pool stops at wall-110; the gully is a second water, with the mossy rock at about (1003,1169) to (1020,1183) at its north-west end. The gully's far end is rounded by hand, as the data is cut off straight there."
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
json.dump([
{"id":"F004","reply":"fixed","text":"All the clefts named are gone: at each one the wall and the floor's edge run on from one side of the mouth to the other, on the same points. The small notch left by one more cleft, at (741,1132) on wall-37, is gone too. The tunnel mouths, the rest of the walls and the west pool are as they were. The handoff clefts now says that they are left out on purpose.","changed":["wall-8","wall-38","wall-10","wall-37","wall-35","wall-t381f0.4","wall-t6fedf.1","floor-1","floor-7","floor-5"]},
{"id":"F003","reply":"fixed","text":"A natural wall line, wall-110, now runs from ledge-1 at (1002,1173) along the foot of the rock, over (1004,1178) and (1008,1182), to the corner of wall-t6fb2e.3 at (1011,1194). The pool is on its west side, the gully on its east side. The handoff fall tells the decorator to end the water of the lower pool at this line.","changed":["wall-110"]}],
open('out/replies.json','w'),indent=1)
p='out/report.md'; r=open(p).read()
new='''# Dho Gates, 272/1, r0 of the run for the regeneration ticket (#756)

## Findings
- F004, fixed: the clefts round the three western halls and in two tunnels are left out, as W-07 asks. Walls and floor run straight across their mouths. One more small notch of the same kind, at (741,1132), went with them.
- F003, fixed: a wall line (wall-110) now parts the pool under the fall from the gully.

There were no remarks. The changed way to Cirdas Caverns (floor-12) is kept as it was on master. Everything else is untouched.

## Unsure
- That nobody can enter the clefts rests on the pictures and the surveyor's handoff; nobody has tried it in the game.
- South of the rock wall-110 crosses open water: the pool and the gully join there in the texture. The line follows the game map.
- `svgq finish` still lists three of the rieve barriers' doors and nine low drops of up to 1.4 yalms. Neither comes from this round; the handoffs rieve-doors and wall-shelves are about them.

# The run of 2026-12-27, for the record

'''
open(p,'w').write(new+r.split('\n',2)[2])
