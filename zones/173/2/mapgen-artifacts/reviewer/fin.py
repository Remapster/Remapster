import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage']['K-10']="no floor here; the side tunnel is cut at K-9's lower edge as meant"
d['coverage']['H-10']="junction, two pools and the cave mouth fit the texture; the wall ends meet with a notch at d4, see the finding"
d['coverage']['J-9']="south wall fits; the hall pool lies where the texture shows it; the side tunnel's west wall is right and its cut is open"
d['summary']="The map is sound: walls, galleries, rock bridge, stream openings, pools and the shell cave agree with the heights, the texture and the game's map, and every way is open. Only small blemishes are left: the exit arrow beside its road, a notch in the shell cave's wall, hard cut ends, and the rock bridge missing from the surveyor's layer."
d['new']=[
{"agent":"cartographer","cell":"B-8/d3","box":[226,1003,341,1080],"ids":["floor-2"],"severity":"low","category":"design","title":"the faded road bends west, away from the exit arrow",
"text":"floor-2, the context floor past the zone line to Eastern Altepa Desert, runs on round the bend to x 230. The arrow at x 310 points north, as on the game's map, so it starts beside the road (at 310, 1013) and seems to leave it through its side. The game's map ends the road at the zone line, below the arrow. Right would be a short stub: end floor-2 at about y 1040, before it turns west, so that the fade runs out under the arrow."},
{"agent":"cartographer","cell":"H-10/d4","box":[1058,1306,1080,1330],"ids":["wall-ta16de"],"severity":"low","category":"correctness","title":"notch where two walls meet at the shell cave's south side",
"text":"At about (1068, 1315) wall-ta16de ends on the cave's wall, and the two strokes show as blunt ends with a thin gap and a burr between them. The rock runs on there without a break. Right looks like one unbroken line round the corner: join the two lines into one path, or let them run through the corner on the same direction."},
{"agent":"surveyor","cell":"H-9/d1","box":[1066,1048,1112,1132],"ids":[],"severity":"low","category":"missing","title":"the rock bridge is cut out of the layer",
"text":"The layer tunnel shows the hall floor (-1.5 yalm) at x 1081 to 1095, y 1060 to 1120, and not the rock bridge over it at 4.8 yalm, which mg view shows and the game's map draws. The cartographer drew it all the same, so the map is right, but the pictures and the walkable floor the later roles work from lack it. Right would be a layer, or an op, that shows the bridge as well as the floor below. Also in: H-8, I-8, I-9."},
{"agent":"compose","cell":"N-8/b1","box":[1770,905,1794,1014],"ids":["floor-1"],"severity":"low","category":"design","title":"floor that goes on into other maps ends in a hard straight edge",
"text":"At x 1792 the hall's floor tone and both walls stop on a ruler-straight line, and the side tunnels are cut the same way at y 832, 960 and 1216. The game's map lets the hall fade out here. Right would be a short fade at these cuts, as at the zone line in B-8, so that they read as a way that goes on. Also in: N-7, K-7, L-7, M-7, G-8, H-8, I-8, J-8, J-9, K-9."}]
json.dump(d,open(p,'w'),indent=1)
open('out/notes.md','w').write("""# Review 1, map 173/2

No fault that would mislead a player; four low findings.

Unsure of:
- **Gallery edges.** The walkable data has gaps between the rock columns through which the galleries join the hall. The heights there fall 4 to 5 yalms within 2 to 4 yalms, the 3D view shows rock faces and the game's map draws a line, so the lines stay. Someone in the game could check (968, 1046) and (992, 1054).
- **The four rock humps in the hall** (K-8), about 4 yalms high, are not drawn. The game's map leaves them out too.
- **Tone.** Galleries and bridge are about 5 yalms over the hall and hardly differ in tone from it. The lines carry the difference, so no finding.
- **The reports.** The loose ends are the cuts to other maps; the island at L-7 is the north shelf, reached from another map; door _4t2 is the shell. The drops listed are rock at the foot of drawn walls, or the loop past the zone line, which is left out on purpose.
""")
