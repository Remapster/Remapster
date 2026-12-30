import json
arrows="All eight hall arrows cross a ledge that falls from 3.97 to -0.04 yalm between points 8 px apart, and point down. stops.geojson has a drop in the same direction at each, with way_back false. None has to go. The twelve arrows in the rotundas have the size and place of 161/15 and were left so."
d={"format":"remapster-review-delta/1",
"summary":"The map matches its approved original, 161/15, apart from the title and the [S] colours. The eight arrows of the great hall are borne out by this map's own heights, and the red arrows have the narrow bright glow, with the wall line fading in it. No finding.",
"remarks":{"decorator:hall-arrows-from-161":"followed: "+arrows,"reviewer:hall-arrows-from-161":"followed: "+arrows},
"coverage":{
"S1":"Place 3: a small stack of crates and jars in the middle of the north-west hall, about 12 px wide, with floor all round it. Too small to draw; the game map has nothing there. Clean.",
"S2":"Places 4 and 5: small crate stacks in the north-east hall, one along the north wall. They close no way and are too small to draw. The wall is as on the original. Clean.",
"S3":"Place 2: a small crate stack on the south-west platform of the great hall, open floor round it, rightly not drawn. The arrows drop-hall-west-s and drop-hall-south-w beside it point down their ledges.",
"S4":"Place 1: hanging cages over the open floor of the south-west hall. They change nothing people walk on, so nothing is drawn. Clean.",
"S5":"Place 6: a small crate stack in the middle of the south-east hall, open floor round it. Too small to draw. Clean.",
"whole":"Same ways, walls, ledges, stairs and central hole as the original, and the same as the game map and the walkable floor. Twenty one-way arrows on both maps, each with the narrow bright glow and the line fading in it. There is no two-way arrow here. The drops without a line that the check lists are crate stacks."},
"new":[],"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 138/3, Castle Zvahl Baileys [S], regeneration ticket #448

No finding. The map has what the ticket asks for, and all eight arrows of the great hall stay.

## The eight arrows of the great hall

Heights are from this map's height map, 4 px before and 4 px behind each ledge. `stops.geojson` has a drop at each one in the arrow's direction, with no way back up.

| arrow | crosses the ledge at | from (yalm) | to (yalm) | points |
|---|---|---|---|---|
| drop-hall-north-w | (980, 938) | 3.97 | -0.04 | east |
| drop-hall-north-e | (1004, 951) | 3.97 | -0.04 | west |
| drop-hall-south-w | (980, 1026) | 3.97 | -0.04 | east |
| drop-hall-south-e | (1004, 1048) | 3.97 | -0.04 | west |
| drop-hall-west-n | (940, 980) | 3.97 | -0.04 | south |
| drop-hall-west-s | (968, 1004) | 3.97 | -0.04 | north |
| drop-hall-east-n | (1026, 980) | 3.97 | -0.04 | south |
| drop-hall-east-s | (1046, 1004) | 3.97 | -0.04 | north |

## The ticket (#334)

- The glow is narrow and bright, and the wall line fades in it. I looked at six arrows of the hall and three of the north-west rotunda at zoom 8 and 12, beside the original: they look the same there. All twenty use the same stencil.
- This map has no two-way arrow, so the longer tail does not show here.

## Routes

- North stairs (H-6) to the north-west and north-east rotundas: open both ways, clear.
- South stairs (H-9, H-10) to the south-west and south-east rotundas: open both ways, clear.
- Four corner halls (F-6, J-6, F-10, J-10) to their rotundas: each ends in a drop with an arrow, clear.
- Great hall (G-7 to H-8), platforms to the sunken cross: eight ledges, each with an arrow down, clear.
- Sunken cross to the central hole (H-8): filled dark, no arrow, as W-11 asks.
- Great hall to the rotundas: eight corridors, each ending in a drop with an arrow, clear.

## Unsure of

- **Two upright faces in the great hall**, `wall-t6f60b` and `wall-tdfac4`, carried over from the last report and not looked at again in 3D. The walkable floor runs through both, and neither the game map nor the original shows them. If the game stops people there, both maps lack a wall.
- **More crate stacks than the list has**, near (1035, 1015), (1035, 921), (1012, 962) and (922, 1050). They are as small as the listed ones, so nothing is drawn. Whether the original zone has them I could not tell.
- **The arrows are small at zoom 1.** They are at 30 % of the stencil, the least L-06 allows. The remark `hall-arrows-from-161` settles this for the twelve in the rotundas; the eight in the hall have the same size as on the original.
""")
