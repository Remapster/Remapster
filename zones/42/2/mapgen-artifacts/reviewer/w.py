import json
d={"format":"remapster-review-delta/1",
"summary":"The map follows its original, and the four cave tunnels whose exits are gone have a wall at their ends and no exit label. But the stops data has an unseen wall across each tunnel near the cave, so the tunnels are open on the map where people coming from the cave are stopped. The rest is as on the original.",
"remarks":{},
"coverage":{
"S1":"Both west tunnels are closed cleanly at their dark ends (x 861 and 883), and the walls join. But an unseen wall crosses each one near the cave, at (943, 650) and (966, 775): raised as a finding.",
"S2":"Both east tunnels are closed cleanly at their ends (x 1201 and 1231), and the walls join. But an unseen wall crosses each one near the cave, at (1105, 663) and (1118, 761): same finding. The sliver of gone ground in I-6 lies on that wall.",
"whole":"Beside the original only the four tunnels, the exit labels with their arrows, the title and the zone's colours differ. Game map, texture and walkable floor show no other way, wall, water or building of this zone alone. Low channel, dashed crossings, bridge, pits, altar and both names are as on the original."},
"new":[{"role":"cartographer","cell":"H-6","box":[855,610,1240,815],
"ids":["floor-1","wall-tf89b1","wall-1","wall-2","wall-3","wall-4"],
"severity":"medium","category":"wrong",
"title":"The four cave tunnels are open where unseen walls stop people",
"text":"The map shows four dead-end tunnels that one can walk into from the cave. stops.geojson has an unseen wall across each of them, close to the cave, and each stops people who come from the cave side: north-west (935, 658) to (950, 642), south-west (960, 767) to (971, 782), north-east (1097, 655) to (1112, 671), south-east (1112, 768) to (1124, 754). They span the floor but for at most about 4 px at one end, and lie inside the brief's boxes of the four gone exits. The sliver of gone ground in I-6 lies on the south-east one. The handoff closed-tunnels says that people still walk to the dark ends and does not mention these walls. reachable.geojson does count the tunnels as reached, so check that first: the south-west wall leaves only 1 to 2 px free at its ends, and no exit or passage is listed in any tunnel. If nothing shows a way past the walls, E-01 and E-11 apply: close each tunnel with a natural wall along its unseen wall, joined to the tunnel's two sides, and take out the floor and the walls behind it. The short piece on the cave side stays. If people do get in, keep the tunnels and say in the handoff how. Also in: G-5, H-5, I-5, G-6, I-6, J-6."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 42/2

One finding, medium, for the cartographer: the four cave tunnels are drawn open from the cave to their dark ends, but `stops.geojson` has an unseen wall across each of them near the cave. The review of 2026-12-25 did not mention these walls.

## Routes

- Cave (H-6) to the north-west tunnel, by H-5 and G-5: reads as a dead end one can walk into; an unseen wall stops people at about (943, 650). Raised.
- Cave to the south-west tunnel, by H-6 and G-6: the same at about (966, 775). Raised.
- Cave to the north-east tunnel, by I-5: the same at about (1105, 663). Raised.
- Cave to the south-east tunnel, by I-6 and J-6: the same at about (1118, 761). Raised.

The routes south of the cave are as on the approved original. I compared them with it and did not walk them again.

## Unsure of

- `reachable.geojson` counts the four tunnels as reached on foot, which speaks against the unseen walls. The walls stop people from the cave side only, and up to about 4 px of floor stays free at one end of three of them. I found no way in, but only a try in the game would settle it. The finding asks the cartographer to check this first.
- The low channel's west end (F-9) and east end (G-9) stay open and fade, as on the original and on the game map. The data has no exit there, and calls the west end out of reach. Left as approved.
- The leader of Breakaway Bridge crosses three walls, where N-11 allows one. It is the approved original's; a change belongs on both maps.
- This game map prints no place names. Breakaway Bridge and Altar of the Dawn come from the original (T-03).
- reach reports three passage points without floor and two islands on the lower way. The original has the same; I did not trace each passage in 3D.
- I cannot see what `alternate.patch` changed on master, as it is not in the sandbox. `gone.md` says that nothing of the last map is gone.
""")
