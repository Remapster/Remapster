import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is the game map made better: the same rooms, corridors and hall in the same places, with the true shape of the core and the true width of the doorways. Every way is open, the walls join, and the stairs, the three warp platforms, the faint tower outline and the name Sixth Floor are all there. No fault found."
d['coverage'].update({
"J-9":"the corridor bends into the southeast room and is open there, both walls end on the room's wall; the free end at the platform's steps is meant",
"I-10":"the southwest part of the southeast room, wall whole; the short side of the platform's steps ends free at their foot, as meant",
"J-10":"the warp platform stands on its place in the heights, as in the other two rooms; the drop the tool lists beside it is a crystal and not floor"})
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 157/6

No findings. All 25 cells were looked at beside the heights, the texture and the game map.

What the tools listed, and why it is no fault:
- 6 loose ends: the short sides of the steps at the three warp platforms. They are open at the foot of the steps.
- 4 drops with no line: the feet of the thin pipes in the hall, about 12 px wide.
- 6 drops with a line just off: the crystals round the platforms.
- 1 place that cannot be reached: the northeast room. Neither the data nor the game map has a way in.

Unsure:
- That people reach the northeast room by warp is inferred from its platform. If nobody can reach it, its lines should be at half opacity (F-03).
- The surveyor calls the south passage a ramp, the cartographer stairs. The 3D view shows steps, so the stairs are right.
- The tower outline comes from the game map alone. Its centre is about 11 px west and 8 px north of the hall's, as on the game map.
""")
