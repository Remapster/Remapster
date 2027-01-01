import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='hollow-shape':
        e['text']="The inner hill (wall-8) and the south-east wall (wall-7) follow the hedges that stop people, by reachable.geojson and the game map, not a bank: the heights are nearly flat there (F005, F006). The land behind them is bare paper, though walkable.geojson has floor on it. The north and east sides of the inner hill and wall-1 follow the banks in the height map, which lie up to about 15 px from the game map's line."
    if e['id']=='low-ledges':
        e['text']="The lines inside the floor are ledges of about 1.1 to 2.5 yalm that the game map does not draw. Their open ends are real gaps where people walk through: at (1053, 907), (983, 1025), (1020, 1033) and (1156, 971). ledge-3 and ledge-6 have no gap: each runs from the outer wall to the inner hill. ledge-18 is the short south end of the drop of ledge-6, past the hill's corner at (985, 1007); the drop goes on there to y 1013, so it is no stray line. The ledge at the south end of the east basin (y 998 to 1004) has no gap: see east-basin-south-end."
h.append({"id":"north-half-by-drops","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[934,744,1196,1004]},"text":"The north half of the hollow, with both basins, is joined to the south half by two drops only, and that is meant: people get in down ledge-3, from the shelf to the north, and out down ledge-6, from the north to the south-west. So it is a round trip one way, and the red arrows one-way-1 and one-way-2 are the only sign of it: both must stay. ledge-6 now ends at the inner hill at (976, 969)."})
h.append({"id":"hollow-west-strip","for":["reviewer"],"applies_to":{"box":[936,966,1000,1056]},"text":"Not changed, as no finding names it: reachable.geojson also ends short of wall-1 in the west, at about x 948 to 953 for y 966 to 1012, and in the south at about y 1040 for x 981 to 998. wall-1 stands up to about 15 px farther out. The game map's line is nearer to reachable.geojson there too. If the same hedge rule is to hold there, wall-1 has to move in."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F005","reply":"fixed","text":"The west and south side of wall-8 now follow the hedge: from (950, 917) by (945, 928), (946, 936), (952, 944), (964, 944), (976, 957) and (976, 969) to (982, 980), down the old lower leg of ledge-6 to (985, 1007), then east to ledge-4 at (1030, 1008). There is no floor between it and the hill. ledge-6 runs from wall-1 to the hill at (976, 969); its last bend and lower leg are part of wall-8 now, so that no line is drawn twice. Its south end, down to (984, 1013), is the short ledge-18. The upper part of ledge-4 is the east side of wall-8. The way south of y 1008 is open. So the north half is now joined to the south by the drops at ledge-3 and ledge-6 only, as in reachable.geojson.","changed":["wall-8","ledge-6","ledge-18","ledge-4","floor-1"]},
{"id":"F006","reply":"fixed","text":"wall-7 now follows the hedge from the end of ledge-3 at (1077, 972) by (1072, 994), (1068, 1005), (1046, 1008), (1040, 1020), (1037, 1037) and (1021, 1040) to (1010, 1051), and on by (1008, 1058) and (1018, 1072) to the tunnel's mouth, as reachable.geojson and the game map have it. The mouth is unchanged and ledge-3 ends on the new wall. The neck above the mouth is about 10 px wide at its narrowest.","changed":["wall-7","ledge-3","floor-1"]}],
 open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Caedarva Mire, map 79/4, round r0 (2027-01-01)

## Findings
- F005: fixed. The inner hill (wall-8) now reaches the hedge in the west and south, and there is no way round the end of ledge-6 any more.
- F006: fixed. The south-east wall (wall-7) follows the hedge, from ledge-3 down to the tunnel's mouth.

## Remarks
- east-basin-south-ledge: done in the last run and still so. ledge-10 is one ledge from wall-6 to wall-5, with no floor south of it.
- both-basins-floor: still so. Both basins are floor, and the ways into them are open.

## Changed on purpose
- The lower leg of ledge-6 and the upper part of ledge-4 are part of wall-8 now, so that no line is drawn twice. What is left of the south end of ledge-6 is ledge-18, 6 px long. The heights show its drop down to y 1013.
- ledge-6 meets the hill at (976, 969). That leaves out a sliver of floor about 4 px wide between the ledge and the hedge.
- The neck above the tunnel is narrower than before, about 10 px at its narrowest, as in the data and on the game map.
- The red arrows are the decorator's, and nothing of them was changed here.

## What follows from it
- The north half of the hollow, with both basins, is now joined to the south by two drops only: in down ledge-3, out down ledge-6. The data says the same. `reach` would call this an island; the handoff north-half-by-drops marks it as meant.

## Unsure
- The hedges come from the collision data and the game map. Nobody tried them in the game.
- wall-1 also stands up to about 15 px outside the ground people reach, in the west (y 966 to 1012) and the south (x 981 to 998). No finding names it, so it is unchanged; see the handoff hollow-west-strip.
- The east basin still ends open in a straight edge at y 924, as before.
- The coasts are read from a game map of 512 px, so they are good to about 4 px.

## Reports
- `lint` names 18 open line ends, as many as before: gaps in ledges, the basin's end at y 924 and the coast lines.
- `doors` names the same three doors as in the last run. `drops` lists 40 places, one fewer than before; they were not each looked at again.
""")
