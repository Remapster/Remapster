import json
CR=["cartographer","reviewer"]
h=[
("two-trims",CR,"Two trims. street: isles, bridges, the ring round Heavens Tower and the walkable roof terraces of the five manors. inside: the same map with the terraces and the hill over the passage off, so that the manor rooms and the way to Toraimarai Canal show.",None),
("heavens-tower",CR+["decorator"],"The great tree and the tower walls over Heavens Tower are removed. The white disc in the middle of the ring is the closed tower, not a hole or water: the game map fills it with gold. Only the entrance strip at (256, 211) has floor.",[232,166,280,217]),
("manors",CR,"The game map draws the manors as gold buildings with a round turret. Turrets and roofs are cut. The white strips round the rooms in inside are cut walls. The white half-moon behind each room is the house's solid back, with no floor.",None),
("consulate",CR,"Consulate of Jeuno: the roof is cut in both trims, nobody reaches it. The white part north of the two rooms has no floor in the data; the building goes on over it, as the game map draws it.",[350,184,369,212]),
("canal-passage",CR,"The passage to Toraimarai Canal runs from the door in the sunk court at (259, 99) south-west down a stair to about (241, 122), under the Hero's isle. It shows only in inside; in street the isle's ground lies over it. The white round it in inside is cut hill, not floor. The game map does not draw it.",[237,96,262,125]),
("wood",CR,"The green ground outside the lake is the wood's floor under the tree crowns. The data counts much of it as reached, but the game map leaves it plain land: the walkable way there is only the brown road. Small angular shapes on it are cut tree trunks.",None),
("road-canopies",CR,"Cloth canopies on poles over the roads to Windurst Waters, Windurst Woods and the Residential Area are removed; the road runs on under them.",None),
("tower-bridge",CR,"The west end of the tower bridge lies over the isle's bank. The 31 square map units of bank under it show in no trim.",[197,222,206,231]),
("south-shore",CR,"A small white patch at (322, 446) is a cut hilltop beside the road, not a hole. The loose crumbs near (70, 375) and west of the residential square are remains of trees.",None),
("removed-shapes",["reviewer"],"Shapes the game map draws that the trims remove: the turrets and roofs of the manors and the consulate, and the top of Heavens Tower. They hide floor or are roofs nobody reaches.",None)]
json.dump([dict(id=i,**{"for":f},text=t,**({"applies_to":{"box":b}} if b else {})) for i,f,t,b in h],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, 239/0 Windurst Walls, r0

## Trims

- **street**: everything more than 3 yalms over the floor is cut: the great tree, the wood's crowns, turrets and roofs. The manors' roof terraces stay, as the data counts them as reached. 99.35% of its floor shows.
- **inside**: the same, with the terraces and the hill over the passage to Toraimarai Canal off. It shows the manor rooms (98.4% or more each) and the passage. 99.35% of its floor shows.

In both, the consulate's rooms show at 97.9%. The bare ground of the hills and islets is kept, as the cut opened holes in it. A few tree crowns west of the residential square are dropped.

The cover passes: 99.36% of all floor.

## Floor no picture shows

The large patches listed are high in the great tree (over 120 yalms) and the canopies over two roads; nobody reaches them. The bank under the west end of the tower bridge is hidden by the bridge.

## Remarks and findings

None open. The findings in the file are about an older drawing.

## Unsure

- Whether people can really walk on the manors' roof terraces: the data says so, and each has a stair.
- The data counts much of the wood's ground as reached. I left it in the count and marked nothing as not floor.
- The game map does not fit the data exactly, so positions come from the data.
""")
