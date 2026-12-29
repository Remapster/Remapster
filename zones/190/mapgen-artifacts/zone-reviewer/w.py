import json
new=[
{"role":"decorator","map":"190/1","cell":"H-10/a1","box":[945,1233,972,1260],"ids":["floor-26"],"severity":"high","category":"missing",
"title":"The stairs down to 190/2 are not drawn",
"text":"The only passage between 190/1 and 190/2 is on this slab, and 190/1 shows a plain light square there. A player on 190/1 cannot see that a way leads down. passages.json has it at (959, 1240). 190/2 draws the other side: a stairway going up north, stair-north-1 to stair-north-6, open at (895, 792). In 3D, from inside that stairway, the flight climbs to the underside of the slab. The texture shows the slab closed, so nothing is seen from above, but a flight that leads to another map of the zone is drawn (F-07 as the ferry has it). Right: stair lines across the climb, running west to east between x 952 and 965, from about y 1242 to y 1252, like stair-nw-1 to stair-nw-3 at the north-west tomb. The top step is at the north end, y 1240; the flight goes down to the south. The edge of the opening is the cartographer's, in a finding of its own."},
{"role":"cartographer","map":"190/1","cell":"H-10/a1","box":[945,1233,972,1260],"ids":["floor-26"],"severity":"high","category":"missing",
"title":"The slab has no opening for the passage to 190/2",
"text":"The passage to 190/2 at (959, 1240) has no opening on 190/1: floor-26 is a whole square with no line on it. A passage has to be open and line up on both maps (E-01), and 190/2 is open there at (895, 792), 13 px wide. The other three tombs of 190/1 and the one on 190/2 (wall-t2ec20) have an open stairwell with a line on three sides. The texture shows this slab closed, but the stairs of 190/2 come up right under it. Right: the same three-sided line, rm-s-wall_built, about M952,1240 L952,1254 L965,1254 L965,1240: open to the north, where the top step is, and closed to the south, where the flight goes down under the slab. The stair lines inside it are the decorator's, in a finding of its own."},
{"role":"cartographer","map":"190/2","cell":"H-8","box":[1011,995,1101,1214],"ids":["wall-tcdd6d","wall-t4d4f3","wall-ta238b","wall-t717b2","wall-7","wall-8"],"severity":"medium","category":"design",
"title":"The courtyard walls are straight here and uneven on 190/1",
"text":"The tomb courtyard of 190/2 and those of 190/1 are the same thing in the game: old walls of rough stone on grass, with the same plan. 190/1 draws them with rm-s-wall, uneven, and 190/2 with rm-s-wall_built, ruler-straight with sharp corners. Side by side they look like two kinds of place (Z-01). The ground on both sides of these walls is grass, and beside grass a wall is natural (W-01), so 190/2 is the one to change. Right: rm-s-wall for the six walls named here, with their points as they are. The lines at the stairs, wall-t2ec20, wall-5 and wall-6, stand on laid stone and stay rm-s-wall_built, as on 190/1."}]
d={"format":"remapster-review-delta/1","summary":"190/2 and 190/14 fit together: their passage is open on both and at the same place. The passage between 190/1 and 190/2 shows on 190/2 only; 190/1 has a plain slab where the stairs come up. The tomb courtyards, the same in the game, have uneven walls on 190/1 and straight ones on 190/2.","new":new,"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r0, zone 190

Three findings places: the passage from 190/1 to 190/2 is not shown on 190/1 (one finding for the decorator, one for the cartographer), and the courtyard walls of 190/2 are drawn in another style than those of 190/1.

## What I am unsure of

- **The slab at (959, 1240) on 190/1.** The game's data shows it closed, from above and from below. The stairs of 190/2 end right under it, and passages.json gives the passage there. I did not find out how it opens in the game. I ask for an opening because the map must show the way. Its size is taken from the other tombs, not measured.
- **Courtyard walls.** They are built of stone but stand on grass. I followed W-01, which goes by the ground. If the editors want such walls straight, 190/1 is the map to change.
- **Plants.** 190/2 has two tufts in its courtyard, 190/1 has trees and no tufts, though small plants grow in the courtyards of both. I raised nothing.
- **Closed side tunnels.** Both 190/1 and 190/2 leave out short side tunnels that have walkable floor, on 190/2 at (960, 928) and (1216, 1120). The game maps leave them out too. I did not look at those of 190/1 in 3D.
- **Map number.** 190/14 has no "Map #" line under its title; the other two have one. mapgen writes it, and the numbering is under discussion.
""".replace("Three findings places: the","There are three findings. The"))
