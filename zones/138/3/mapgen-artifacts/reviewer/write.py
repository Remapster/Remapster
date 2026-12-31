import json
d={"format":"remapster-review-delta/1",
"summary":"The map matches its original, 161/15, apart from the title and the [S] colours. Each of the four round rooms now has one red arrow, at its highest ledge, and the eight arrows of the great hall are still there. No finding.",
"remarks":{"decorator:round-rooms-one-arrow":"followed: drop-nw-nw, drop-ne-ne, drop-sw-sw and drop-se-se stand at the asked places, with the size and direction they have in 161/15: tail on the ledge at about 8 yalms, head on the floor at -4. The other eight are gone from decor.svg and map.svg. The twelve ledges are still drawn, and so are the eight arrows of the great hall."},
"coverage":{
"S1":"Place 3: a stack of crates and jars about 12 px wide in the middle of the north-west hall, floor all round it. Too small to draw, not on the game map. Clean.",
"S2":"Places 4 and 5: small crate stacks in the north-east hall, one along its north wall. They close no way and are not on the game map. The wall is as on the original. Clean.",
"S3":"South-west round room: only drop-sw-sw is left, from the 8 yalm ledge to the floor; ledge-10, ledge-11 and ledge-12 are drawn. Place 2, a small crate stack on the hall's south-west platform, is rightly not drawn. The hall arrows here stand.",
"S4":"North-west round room: only drop-nw-nw is left, tail on the ledge, head on the floor; ledge-1, ledge-2 and ledge-3 are drawn. The hall arrows here stand. Clean.",
"S5":"North-east round room: only drop-ne-ne is left, tail on the ledge, head on the floor; ledge-4, ledge-5 and ledge-6 are drawn. The hall arrows here stand. Clean.",
"S6":"South-east round room: only drop-se-se is left, tail on the ledge, head on the floor; ledge-7, ledge-8 and ledge-9 are drawn. The hall arrows here stand. Clean.",
"S7":"Place 1: cages that hang over the open floor of the south-west hall. The floor under them is walked on and the game map has nothing there, so nothing is drawn. Clean.",
"S8":"Place 6: a crate stack about 12 px wide in the middle of the south-east hall, floor round it. Too small to draw. Clean.",
"whole":"Same ways, walls, ledges, stairs, hole and twelve arrows as the original; the ways agree with the game map and the walkable floor. No exits or names on this map. The 13 drops without a line that the check lists are small spots in the halls: the listed crate stacks and others like them, which an earlier review saw in 3D."},
"new":[],"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 138/3, Castle Zvahl Baileys [S], regeneration ticket #780

No finding. Each round room has one red arrow, as `round-rooms-one-arrow` asks.

## The four round rooms

Heights are from this map's height maps, about 6 px before and behind each ledge.

| arrow | at | ledge (yalm) | floor (yalm) |
|---|---|---|---|
| drop-nw-nw | (885, 821) | 7.96 | -3.96 |
| drop-ne-ne | (1099, 821) | 8.03 | -3.96 |
| drop-sw-sw | (885, 1163) | 7.96 | -3.96 |
| drop-se-se | (1099, 1163) | 8.03 | -3.96 |

- The other eight arrows are gone, also the three that the brief lists as not carried over (`drop-se-nw`, `drop-se-ne`, `drop-sw-nw`).
- All twelve arrows left on the map have the same place, size and turn as in 161/15. I compared their numbers in both files, and the north-west room at zoom 8.
- The eight arrows of the great hall did not change. The last review measured them (3.97 down to -0.04 yalm at each); I did not measure them again.

## Routes

- North stairs (H-6) to the north-west and north-east round rooms: open, clear.
- South stairs (H-9, H-10) to the south-west and south-east round rooms: open, clear.
- Four corner halls (F-6, J-6, F-10, J-10) to their round rooms: each ends at the highest ledge, with its arrow, clear.
- Great hall to the round rooms: eight corridors, each ending at a ledge at 4 or 0 yalms. They have no arrow now, as the remark and W-11 ask; the ledge line shows the edge.
- Great hall (G-7 to H-8), platforms to the sunken cross: eight ledges, each with an arrow down, clear.
- Sunken cross to the central hole (H-8): filled dark, no arrow, as W-11 asks.

## Unsure of

- **Two upright faces in the great hall**, `wall-t6f60b` and `wall-tdfac4`, carried over from earlier reports. I could not look them up: `walls.svg` is not in this folder, though the guide lists it. `stops.geojson` has no unseen wall across any way in the hall, only a piece of 0.3 yalm at (1004, 980), which speaks against a missing wall.
- **More crate stacks than the list has**, near (1037, 1013), (1029, 922), (1012, 962) and (922, 1050). They are as small as the listed ones, so nothing is drawn. I took it from the earlier review's 3D look that they are crates, and did not look again.
- **The arrows are small at zoom 1.** They are at 30 % of the stencil, the least L-06 allows, and the remark keeps their size.
""")
