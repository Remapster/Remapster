import json
d={"format":"remapster-review-delta/1",
"summary":"The map matches its approved original but for the east side of I-8 and door _3u4 in H-8. The raised middle way is open at both doors as the remark asks, its floor east of the gate and the faint covered edge under it are there, and the two side ways beside it end at solid wall. Only the hand-set markers map_a and map_b do not fit the drawing, which is for the editors.",
"remarks":{"cartographer:raised-way-doors-open":"followed: no wall line crosses the way at x 986 (H-8) or x 1176 (I-8), floor-13 carries it on to x 1206, and the faint covered edge wall-30 is there at x 985"},
"coverage":{
"S1":"The way to Castle Zvahl Keep [S] is open and fades out to the west with its stairs; arrow and name follow on its line.",
"S2":"Door _3u4 is open, wall-53 is gone and wall-30 shows faintly under the way. The 3D view shows a grille there, but the game lists it as a door, so open is right. Place 1, a slim pillar, and place 2, crates and a jar, are too small to draw; the drops listed in the side rooms are such things too. The low walk at the north-east is drawn as in the original, shut at wall-50 by a grille that the 3D view shows.",
"S3":"The middle way is open at _3u3 and fades out past it. The side ways end at x 1152, where the 3D view shows solid wall across both and the floor data ends. castle-wall-n and castle-wall-s run down to the middle way without a gap and do not cross it.",
"whole":"Beside the original, the game map, the texture and the walkable floor nothing else differs: ring, corner halls with their round drops and red arrows, side rooms, north and south stairs and the castle wall are alike. The exit's arrow points west and its name is the nearest to the tip."},
"new":[],
"changes":[{"id":"F001","status":"open","why":"Still so: both markers are at x 1155, about 3 px behind the walls at x 1152. New 3D views show solid wall across both side ways. Whether the game moves players on from there needs a look in the game by an editor."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 138/2, Castle Zvahl Baileys [S]

The map matches its approved original except for the raised middle way, which is open at both doors as the remark raised-way-doors-open asks, and the two side ways beside it at I-8, which are closed. The 3D view and the floor data support the closed side ways. Nothing goes back to the cartographer or the decorator.

## Routes

- Castle Zvahl Keep [S] to the middle room, by F-8, G-8, H-8: open, under the west hall; nothing raised.
- Middle room to map 1, by H-8, I-8: open at _3u4 and _3u3; the faint line at x 985 reads as a covered edge, not as a wall.
- East hall to the two side ways, I-8: both are short dead ends with a wall; the 3D view confirms the wall.
- Raised hall down to the north-east low walk and its side room, by I-7, H-7: a drop with no known way back, drawn as in the original.

## Unsure

- The 3D view shows a grille across the way at _3u4. The game lists it as a door, so it is drawn open; whether it opens for players has to be seen in the game.
- The hand-set markers `map_a` and `map_b` lie just behind the walls of the side ways, and the game map draws both ways open (F001). If players are moved on to another map from these spots, the ways must be open again. The files here cannot settle it.
- People can drop from the raised hall into the low walks inside the ring at the north-east and south-east, and no way back is known. The original has no red arrow there either, so this is no finding here.
""")
