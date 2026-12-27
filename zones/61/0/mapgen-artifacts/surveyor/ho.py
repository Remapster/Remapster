import json
CR=["cartographer","reviewer"]
def r(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
H=[
r("vozold-is-floor",CR,"Vozold Island counts as floor no path reaches, but players do get there: home point 1 and both entrances to Navukgo stand on it, and three ways from Halvung come out on it. Draw its two canyons (north, and south-west) as normal floor, not with the paler lines for unreached land. The cover does not count this floor; it was checked by eye only.",[83,170,182,318]),
r("vozold-wall-lines",["cartographer"],"The wall lines follow reached floor, so the canyon walls and tunnels of Vozold Island have few or none. Take them from the picture and the heights of the island trim: the double rock edge round each canyon, and both sides of each tunnel.",[83,170,182,318]),
r("vozold-tunnels",CR,"One tunnel system joins the north canyon (100, 215) with the south-west canyon (100, 257). Its two branches with round chambers at (116, 228) and (116, 244) lead east to Navukgo; the zone lines are at (121, 228) and (120.5, 244). The game map draws only the stubs. They are covered ways. Narrow gaps in a tunnel, such as at (111, 228) and (136, 291), come from the cuts: the floor runs on.",[89,215,134,257]),
r("vozold-volcano",["reviewer","decorator"],"The game map draws a mountain in the middle of Vozold Island. Both trims remove it, since the tunnels run under it. The white and the sea behind it are land, not water or a hole: the coast is the outer edge of the rock.",[102,200,163,282]),
r("islet-west",CR,"The west islet is reached from Halvung by the tunnel at (196, 300), and counts as unreached in the data too. Its floor is the low ground at (200, 288), height 14; the rock round it is at 30. The white rectangle south of it is missing rock top, not a hole.",[185,273,214,311]),
r("south-islet",CR,"The brief calls this a floor behind a door, to draw as an outline in interiors. It is open ground under the sky between rock walls, and the game map draws it as open floor. Draw it as natural floor.",[281,369,294,382]),
r("two-levels",CR,"Tunnels at 5 to 10 yalm run under canyon floor at 23 to 31: under the north-west canyon (219 to 237, 211 to 220), under (332 to 340, 235 to 237), and at (354 to 357, 251 to 254) a tunnel at -5 to 2 under floor at 15 to 20. The island trim shows the upper floor, the lower trim the tunnels.",[218,210,357,255]),
r("ramparts",CR,"The paved bands with round turrets are ramparts, walked on top, 9 yalm over the ground. Five have a gate people pass under: (292, 254.4), (284, 254.5), (273.6, 244), (236, 241.6) and (250, 260). The island trim shows the walk on top, the lower trim the open gates.",[228,232,300,276]),
r("white-is-rock",CR,"White between the canyons is rock removed above the tunnels, or land the data has no top for; it is never floor. Loose thin strips and small islands of ground in it are remains of cut rock: leave them out. Long straight edges on the coast and inland, with right angles, are the ends of terrain tiles, not walls or shores.",[202,160,412,336]),
r("rock-blocks",["reviewer"],"Removed: the high rock blocks over Zaralda Island, which the game map shows only as blank land between the ways. They cover the tunnels and the canyon edges. The volcano north of the floor and the coast rock stay.",[202,160,412,336])]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Mount Zhayolm, 61/0: surveyor's report, r0

## The trims

- `island`: the whole map with the upper floor on top. Shows 98.7% of its target.
- `lower`: the same map with the tunnels under the canyon floors and the open rampart gates. Shows 99.7% of its target.

Together they show 99.7% of all reached floor. The cover passes.

## What is removed, and why

- Zaralda Island: everything more than 3 yalm over the floor, that is tunnel ceilings and rock blocks. The volcano and the coast rock are kept.
- Vozold Island: its volcano, and the tunnel ceilings at fixed heights. A cut measured from the floor does not work here: it goes by the nearest reached floor, which is on another island, and took real canyon floor away.
- `lower` only: five gate arches and one canyon rim over a tunnel end.

There were no remarks and no findings.

## Floor no picture shows

26 places, none of them reached. By their place and height most are lava ground at 16 yalm under the canyons, the sea-level ground under the coast, and rock tops. I judged them from the list and the top view and did not visit each one in 3D.

## Unsure

- Vozold Island and the west islet count as unreached in the data. I take them as floor players walk on, because of the home point and the exits there. No share measures them, so please check them by eye.
- The cuts over the Vozold tunnels are boxes at one height each. Where a tunnel is steep they leave small gaps or a bit of ceiling.
- The tunnel tiles past some zone lines keep their ceiling.
- The lava ground beside the volcano has ragged holes at about (320, 190) and (340, 198). It is no floor.
- The wall lines of Vozold Island are thin; the cartographer has to draw them from the picture.
''')
