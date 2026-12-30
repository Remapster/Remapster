import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The yard of iron fences on the South-West Island is now drawn, true to the texture map and joined at its corners, and the rest of the map is unchanged. One thing is left there: the only way to the north-west part of the island is a gap in the fences so narrow that it looks shut."
d['remarks']={}
d['new']=[{"role":"cartographer","cell":"G-8/a4","box":[828,1070,846,1090],"ids":["wall-34","wall-65"],"severity":"medium","category":"readability",
"title":"The only way to the north-west of the South-West Island looks shut",
"text":"wall-64 closes the way along the north edge, from the outer edge at 859,1036 to the yard, and wall-65 the way along the west, from the outer edge at 820,1083 to 834,1083. So the north lobe (F-8) and the small south-west end (E-9), with the receptacles _0g4 and _0g5, hang on one gap: between the foot of wall-34 at 834,1076 and the east end of wall-65 at 834,1083. A fill test shows it: with that gap shut, both parts are cut off. The gap is about 7 px between the lines and only 4 px of floor stay visible, so at normal size a player sees a closed fence. The 3D view shows a clear opening there, about 4 yalms wide (mg view 16 0 --at 815,1066 --yaw 135 --pitch -10). Right would be about 10 px of free floor or more, as at the gates, and as you did for the gap near 858,1154: for example, end wall-34 on wall-36 at 834,1070, or end wall-65 a few px farther west as well. Add the gap to the handoff fences-way-in. wall-64 and wall-65 are among the fences you call unproven; keep them, as the 3D view shows them, but name in fences-unsure that this way depends on them."}]
d['changes']=[
{"id":"F001","status":"open","why":"Nothing changed on the ruined walls: the square ends named in the last review are still there, such as wall-4 at 770,854, wall-9 at 854,887 and wall-30 at 1597,1392. The new fences show the same mix, for example wall-34's top at 834,1051 square beside wall-40's tapered top at 898,1042. It is for compose."},
{"id":"F003","status":"fixed","why":"The long runs are drawn where the texture and height maps have them, joined at the corners, with floor on both sides, and the groups at H-9 and H-10 too. Leaving out gravestones, single posts and short runs is fine. That wall-64 to wall-84 are not proven to stop people is said in fences-unsure; the 3D view shows the same fence there. The narrow gap at 834,1079 is a finding of its own."},
{"id":"F004","status":"open","why":"Nothing changed: the map still has no name at 1277,922. It waits for the editors' answer on whether a device like this counts as an exit with a name."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes'); j=r.index('## What I am unsure of')
routes=r[i:j]
k=routes.index('- South-West Island, E-9'); e=routes.index('\n',k)
routes=routes[:k]+"- South-West Island, E-9 and F-8 to the yard at G-9: only by a gap of about 7 px near 834,1079, which looks shut; raised.\n- South-West Island, yard (G-9) to the well, I-9, gate end H-10 and G-11: open; the gap to the well near 858,1154 can be seen."+routes[e:]
open('out/report.md','w').write("""# Review r1 of map 16/0, Promyvion - Holla (regeneration)

The 25 cells of this review were looked at; the other 40 have not changed since r0. The fences are drawn, so F003 is fixed. F001 (low, for compose) and F004 (low, for the editors) stay open. One finding is new:

- **The only way to the north-west of the South-West Island looks shut** (medium, cartographer; G-8). The gap is real, but only 4 px of floor show.

"""+routes+"""## What I am unsure of

- **wall-64 to wall-84.** The texture map and the 3D view show these fences, the height map and the barriers do not. If people can walk through them, wall-64 and wall-65 close two ways that are open. That has to be tried in the game.
- **How dense the yard is.** It is the busiest spot of the map and the game map shows none of it. I think it helps, as players have to walk round the fences, but the editors may want fewer lines.
- **Hall of Transferrence.** The position is set by hand, and four more devices of the same kind have no exit in the list.
- **The exit arrow** lies in the drawn way and not past its end (E-05), because the Spire stands right there. I left it.
- **What one sees in the pits** I took from the remark; I did not check it in the game.
""")
