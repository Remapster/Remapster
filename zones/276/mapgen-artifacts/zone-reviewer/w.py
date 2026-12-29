import json
new=[
{"role":"data","map":"276/1","cell":"L-7","box":[1340,789,1656,985],"ids":[],"severity":"high","category":"missing",
"title":"The large east hall and its bridge are on no map",
"text":"The game map of 276/1 draws a small diamond platform at about (1364, 888), a corridor east from it, and a large square hall from about (1460, 789) to (1654, 985). The finished map has only paper there, and 276/2 does not have the place either. It is real: `mg view 276 1 --at 1364,888 --yaw 90 --pitch=-15 --height 470 --of zone` shows the platform, the bridge and the hall's doorway; from above (`--at 1500,888 --pitch=-90 --height 600 --fov 60`) the hall lies where the game map has it. The same view with `--of 1` is empty there, so the cut leaves this geometry out of 276/1, and the roles' texture, walls and walkable floor never had it. Right: the cut gives the platform, the bridge and the hall to 276/1, and they are then drawn as floor with walls, as on the game map. Also in: K-7, L-6, L-8, M-6, M-7, M-8."},
{"role":"decorator","map":"276/2","cell":"I-8","box":[1014,992,1158,1136],"ids":["shaft.outline"],"severity":"low","category":"design",
"title":"The central square has another line than on 276/1",
"text":"Both game maps draw the same square, 144 px wide, at the end of the central corridor, in the same line. 276/1 draws it as west-square in rm-s-building (dark, 2.5 px), 276/2 as shaft.outline in rm-s-decoration (lighter brown, 2 px), so one thing looks like two (Z-01). L-01 gives a landmark's outline rm-s-building. Right: shaft.outline in rm-s-building; its shape and its opening stay. Also in: H-8, H-9, I-9."},
{"role":"cartographer","map":"276/1","cell":"I-7","box":[1106,878,1140,898],"ids":["floor-90"],"severity":"low","category":"design",
"title":"The way into the central square is not dashed as on 276/2",
"text":"On both maps the central corridor runs into a doorway of the same build and fades out inside the square. On 276/2 (floor-7) the sides are dashed there, on 276/1 (floor-90) they are solid. In `mg view 276 1 --at 1180,888 --yaw 270 --pitch=-5 --height 525 --of zone` the way goes in through the doorway in a wall, so the building lies over it, and E-02 asks for dashes. Right: data-covered=\"yes\" on floor-90."},
{"role":"cartographer","map":"276/1","cell":"I-4","box":[1152,420,1256,524],"ids":["wall-6","wall-7","wall-10","wall-11","wall-17","wall-18","wall-23","wall-24","wall-27","wall-28","wall-32","wall-60","wall-44","wall-45","wall-46","wall-49","wall-51","wall-55"],"severity":"low","category":"correctness",
"title":"The alcoves of the diamond halls have another shape than on 276/2",
"text":"The diamond halls are the same building piece on both maps, with the same texture, but have two outlines. On 276/2, for instance the hall at (1052, 712), an alcove is a pointed corner with a small step on each side, all in slanted lines, which is what the texture shows. On 276/1 it is a narrow neck with level or upright sides and a tip, for instance at (1204, 513) and (1163, 472), which the texture does not have. Right: the alcoves of 276/1 drawn as on 276/2. The other halls of this kind on 276/1 are round (1460, 664), (628, 792), (1588, 1240), (692, 1432) and (1332, 1368). Also in: K-5, E-6, L-10, E-11, J-11."},
]
json.dump({"format":"remapster-review-delta/1","summary":"The two maps do not overlap and agree in name, walls, level of detail and tones, and each central corridor is open where it leaves its map. One place is on neither map: the large hall in the east of 276/1 with its bridge, which the game map draws and the cut leaves out. Three small differences in style remain between the maps.","new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, zone 276

Four findings: one high, for `data`, and three low.

- **The east hall of 276/1** is the one that matters. The game map draws it and the zone's geometry has it, but the cut gives it to no map. It is for `data`, because the roles have no pictures of it. A finding for `data` starts no round of its own, so an editor has to decide on it.
- `passages.json` lists 47 spots, but none joins 276/1 to 276/2: all lead to floor the game gives no map ("0"). 45 of them are on 276/1 at one height, 338.9, far below its halls (430 to 531). I took them for the ground under the halls, not for ways out.

## Unsure

- What the hall is for, and whether players can walk into it in the game. I saw its floor and doorway, not a way from the other halls; the game map shows none either.
- How the two maps are joined. No walked way between them is in the data; a warp is likely. Nothing on the maps says so, and the style guide does not ask for it yet.
- The central squares: I took them for the same kind of thing on both maps, by the game maps and the doorways. They may be two different shafts; the line should be the same all the same.
""")
