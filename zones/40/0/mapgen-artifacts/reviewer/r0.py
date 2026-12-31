import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The map reads well and follows its original. The tunnel at F-6 and the cave at K-6 are now gone, as the remarks ask, and the cliff runs on unbroken across both mouths. The closings at D-7, F-10 and I-9 stand. No new finding.",
"remarks":{"cartographer:f6-tunnel-shut":"followed","cartographer:k6-cave-shut":"followed"},
"coverage":{
"S1":"The F-6 tunnel is gone, floor and dashed sides. wall-2 runs on by (759,737) and (764,736) to (770,736) and meets wall-tb8434 there without a gap; the floor ends along it. The loose rock wall-62 stands free in front. Nothing is drawn behind.",
"S2":"The K-6 cave is gone, floor and dashed sides. wall-t040ba.1 runs on by (1385,815), (1383,809) and (1385,806) to the coast line at (1391,807) and joins it. The small corner of beach before it is asked for by the remark. Nothing is drawn behind.",
"S3":"The D-7 way is still closed at the new rocks, about (559,853); both walls meet there and nothing is drawn behind.",
"S4":"The F-10 cave, its exit, name and arrow are gone. The cliff wall-tb4765 runs down to the shore and joins it; the pale wall-t47443 is as in the original.",
"S5":"The I-9 way is still closed along the fence at y 1104, from wall-tb7e8e to wall-te83aa, joined at (1162,1105). Nothing is drawn behind.",
"whole":"Beside the original, the game map, the texture and the walkable floor: coast, islets, roads, hills, landmarks and names are the same. All five exits are closed, with no exit name, arrow or leader left. The covered way at G-10 is as in the original: the table lists no change there, stops.geojson has no unseen wall, and in 3D I saw none across either end."},
"new":[],"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 40/0, Dynamis - Buburimu (fifth loop, regeneration ticket #757)

No new finding, and nothing is open. Both new remarks are followed: the tunnel at F-6 (f6-tunnel-shut) and the cave at K-6 (k6-cave-shut) are gone, and the cliff closes both mouths. This replaces what my earlier reports said of the two: they had let them stand.

## Routes

The first review of an alternate walks only near its spots.

- Main floor by I-8 to the south gate, I-9: closed by a wall along the fence. The road stops short of it, as in the texture. Clear.
- Outpost, E-7, to the end of the way at D-7: closed at the new rocks. Clear.
- F-7 by the ledge with its red arrow to F-6 and round to G-6: the cliff runs on past the loose rock, with no opening. Clear.
- Beach at K-7 to the headland at K-6: the cliff meets the coast line; a corner of a few px is left before it, as the remark asks. Clear.
- Khoonta Dunes, G-9, to the headland and shore at F-10: the cave is gone, the cliff closes to the shore. Clear.
- Beach at G-9 by the covered way at G-10 to the beach at H-9: open, as in the original. Clear, with the doubt below.

## What I am unsure of

- **The covered way at G-10**, (882,1217) to (914,1225). It is the only sea cave left on this map. No data shows it shut: no change is listed there, stops.geojson has no line there, and I saw nothing across it in 3D. But the simulated walker started south of the I-9 fence and never got to the main floor, so reachable.geojson and stops.geojson say little about this place. The brief calls the way and the beach at (848,1195) out of reach for the same reason. If the way is shut in the game, people who drop onto that beach could not leave it. The remarks do not say that anybody tried it; it is worth a try in the game.
- **The fence at I-9.** I know of nobody who tried it in the game. If people can pass it, the way comes back.

## What the tools flag and I let stand

- reach, doors, labels, leaders, decor-check: nothing but what the approved original has too. reach calls the main floor an island, as the map has no exits.
- drops: 17 beside walked floor are not in the original's list, the tallest 1.3 yalm and all short. I read the list and looked close only at the two by the rocks of F-6. I raised none.
- gone.md: its two spots are the tunnel and the cave, which are meant to go.
""")
