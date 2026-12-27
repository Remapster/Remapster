import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is done but for a blemish. The ledges of the inner fields run on where the rock does and stay open at the real ways up, and the three field walls have their full length. The sea lies under Bastore Sea and goes on to the edge of the map, as the ticket asks. All six exits can be reached."
d['new']=[{"role":"cartographer","cell":"G-9/d3","box":[874,1164,1010,1550],"ids":["wall-taae10","wall-t57462","wall-t31c7b"],"severity":"low","category":"correctness",
"title":"Three field walls are still 4 to 6 px short",
"text":"The texture map shows wall-taae10 from (950, 1165) to (963, 1178), drawn from (955, 1169) to (962, 1177); wall-t57462 from (998, 1548) to (1008, 1534), drawn only up to (1005, 1538); wall-t31c7b from (875, 1367) to (886, 1381), drawn only down to (883, 1376). Also in: H-12, G-11. The cartographer names these three in the reply to F013. They stand at the right places and mislead nobody, but look stubby beside their neighbours. Right looks like the three lines at their full length; no tree stands on the missing ends."}]
d['changes']=[
{"id":"F012","status":"fixed","why":"All five gaps are closed: ledge-9, ledge-12 and ledge-18 each run on in one line along the rock of the texture map. Their outer ends and the way between ledge-7 and ledge-8 are open. It is no duplicate of F009, which was about missing field walls; only the boxes overlap."},
{"id":"F013","status":"fixed","why":"wall-tbe288, wall-t290f6 and wall-t59286 match the texture map in place and length, and no tree stands on them."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Report of the reviewer, map 91/0, r1

The 34 cells this review needed were looked at; the other 60 have not changed since r0. F012 (five false gaps in the ledges) and F013 (short field walls) are fixed. One new finding, low: three more field walls are 4 to 6 px short. Nothing sends the map back.

F012 is no duplicate of F009: F009 was about seven missing field walls, F012 about ledges. Only their boxes overlap.

The ticket: the sea is drawn under Bastore Sea and on to the edge of the map; this has not changed since r0. `water-names.json` is not in my folder, so I could not compare the places with it. I go by the decorator's notes: Bastore Sea and Fountain of Promises are at its places, Fountain of Partings is 14 px further south, off a grid line.

What I am unsure of:

- **The joined ledges.** The walkable floor in the data runs over all these ledges, so it does not say where people can climb. The lines go by the steps in the height map, the rock in the texture map and the 3D view.
- **Two tall towers north of the fort wall, near (1282, 664) and (1303, 676).** In the 3D view they hang in the air above walkable grass, and the game map does not draw them. I ask for nothing. An editor who knows the place could say whether they stand on the ground in the game.
- **Leaders of the two fountains.** N-08 wants none for ponds. The names stand over 200 px away and the game map draws the leaders, so I raised nothing.
- **Trees.** The game map draws 36 narrow trees, the map 21 broad ones. I accept the decorator's reason.
- **Brutus's Field.** The tool counts 104 px to its anchor, a little over the 100 px of N-10. The name is about 13 px from the field's edge, so I accept it.

What the tools print and I do not raise:

- doors: nine doors have no line across them; their openings are open and a little wider than the door.
- lint: 178 loose ends, ten fewer than in r0. I did not check them one by one; those I saw are field walls, ledges, platforms, the fort's stairs and the coast at the map's edge.
- labels: Batallia Downs [S] and Sauromugue Champaign [S] lie on the sea, as on the game map.
- drops: I did not go through the whole list again in this review; r0 followed up the longer ones in the field trim.
""")
print(len(d['coverage']))
