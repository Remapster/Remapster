import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="One cave way from The Boyahda Tree leads round a bend and through a neck into a single round arena. Rim, floor, exit, arrow and name are right and easy to read, and nothing needs to be changed. Open for the editors: whether people can climb the low rock banks beside the floor, above all the shelf south of the arena."
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, Cloister of Storms (202/102)

No findings. All 43 cells were looked at. lint, reach, doors, labels, leaders and decor-check are OK. The drops check lists two places beside walked floor, both on the rock banks below.

## Routes

- The Boyahda Tree to the arena: D-4, E-4, F-4, G-4, H-3, I-4, I-5, I-6, I-7, I-8, I-9. Open all the way, the neck in I-8 too. Nothing raised.
- The arena back to The Boyahda Tree: the same cells. The way fades out in D-4, and arrow and name say where it goes. Nothing raised.
- Round the rim of the arena: H-9, G-10, G-11, H-12, I-12, J-12, K-11, K-10, J-9. Closed all round, with no opening that misleads. The banks behind it are under "Unsure".

There is no game map to lay beside the map.

## Unsure

Nobody has tried these in the game. All are drawn as rock outside the rim. Slopes are measured from the height map over about 8 px, so they are good to a few degrees.

- South shelf (H-12, I-12; about x 1025 to 1225, y 1517 to 1593): the data calls it reached. Its foot rises 1.1 yalm or more at about 60 degrees at each place measured, over the 45 degrees people can walk. If people do get up, it needs floor, a ledge along its foot and a rim behind; whether it needs a red arrow depends on whether they can walk back.
- Bank north of the way in (G-3; about x 836 to 930, y 365 to 430): the data has no path up. At x 836 to 856 its foot is only about 45 degrees, so this is the closest call.
- Bank northwest of the arena (H-9; about x 966 to 1040, y 1085 to 1155): no path up in the data. Its foot is about 60 degrees, but only about 1 yalm high near (985, 1155).
- Bank east of the way (J-6; about x 1240 to 1270, y 705 to 785): no path up in the data. Its foot is about 50 degrees at the gentlest place.

The decorator found no crystal or other landmark in the geometry, and I saw none in the texture or height map. If the game shows one in the arena, the data here does not have it.
""")
