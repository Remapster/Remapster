import json
J=lambda **k:k
new=[
J(map="169/2",role="cartographer",cell="E-9",box=[461,1050,776,1267],ids=["wall-110","wall-111","wall-112"],severity="medium",category="wrong",
 title="The west tunnels are pale here, but map 1 leads into them by an open way",
 text="wall-110 and wall-111 (tunnels west of the west hall) and wall-112 (round room east of it, box 888,1229 to 947,1267) carry data-unreached, so they are drawn pale, as a part nobody can reach. Map 169/1 shows its way at (1088, 1184) open and at full strength, and it leads to (576, 1056) here. passages.json lists it as a floor passage 7 yalms wide. In mg view --of zone the canal bed of map 1 runs level (-21.5) through an open arch into this tunnel, with no step, bars or door, just as at the way at (1280, 1120) of map 1, whose tunnel is walked. doors.md of either map lists no door there. At the other end the tunnel opens by the same arch into the middle channel of the west hall (776, 1248), and that channel runs on under the bridge to the arch at (888, 1248) and the round room. walkable.geojson of map 2 leaves all of this out, but that of map 1 reaches the mouth at x 1087. Right: the lines at full strength, as on the other tunnels. If you have data that shows the way is shut, say which, for then map 1 must close it."),
J(map="169/2",role="decorator",cell="E-9",box=[461,1101,947,1267],ids=["pillar.west-1","pillar.west-2","pillar.west-3","pillar.middle"],severity="medium",category="wrong",
 title="Four pillars are pale with the west tunnels",
 text="pillar.west-1, pillar.west-2, pillar.west-3 and pillar.middle carry data-unreached because their rooms do. Those rooms are reached from map 169/1 by the open way at (576, 1056); the cartographer has a finding on the walls wall-110, wall-111 and wall-112. Right: these four at full strength, as pillar.north, pillar.east and pillar.south. Keep them the same as the walls of their rooms: if the cartographer shows that the way is shut, they stay as they are."),
J(map="169/1",role="cartographer",cell="H-8",box=[1049,1050,1062,1062],ids=["wall-t09938","wall-t7aa8c"],severity="low",category="design",
 title="The pillars of two round rooms are octagons here and circles on map 2",
 text="wall-t09938 (round room at 1056,1056) and wall-t7aa8c (round room at 672,1120) draw the pillar as an eight-sided wall. Map 169/2 draws the same pillar in seven round rooms as a circle of 6 px radius, a landmark by the decorator. In 3D it is the same round stone pillar on both maps. Z-01 asks for one drawing. Right: take out these two outlines and keep plain floor there, as the decorator draws the circles. Also in: E-9."),
J(map="169/1",role="decorator",cell="H-8",box=[1049,1050,1062,1062],ids=[],severity="low",category="design",
 title="Draw the pillars of the two round rooms as on map 2",
 text="Map 169/2 draws the pillar in the middle of its round rooms as a circle: rm-f-paper with rm-s-building, radius 6, on landmarks (pillar.north there). Here the cartographer's wall-t09938 and wall-t7aa8c are octagons, and there is a finding to take them out. Right: the same circle at (1056, 1056) and at (672, 1120). Also in: E-9."),
J(map="169/1",role="decorator",cell="F-9",box=[734,1112,802,1128],ids=[],severity="low",category="missing",
 title="The hall's middle channel has no step lines, the same hall on map 2 has them",
 text="The great hall here and the west hall of map 169/2 are the same building: the height maps show the same low, broad steps down to the bridge in the middle channel. Map 2 draws them (stair.west-hall-bed.1 to .4), this map draws none. Right: the same four lines across the channel, at x 755, 759, 777 and 781, from y 1112 to 1128. Map 2 also has two such lines at the lower end of each canal bed (stair.bed-west.1 and .2 and the like), and map 1 has none there: its height map shows the steps at the end of the west canal, at x 1069 and 1073. Look at the ends of the other canals too. Also in: H-9."),
J(map="169/2",role="cartographer",cell="G-6",box=[800,735,870,865],ids=[],severity="low",category="correctness",
 title="The same height has another tone than on map 1",
 text="The tunnels and canal beds lie at about -21.5 yalms on both maps. Map 169/1 shows them a clear shade darker than the walkways at -16; here the tunnels have the plain tone of the walkways and the beds are lighter than on map 1. A player who takes the way at (832, 800), (1344, 928) on map 1, goes from dark floor to light floor at one height. Map 1 has its three heights set (-42.5, -12.5, 77.5); here none is set, so the main floor is -16.56 and one step down takes 15 yalms, not 7.5. Right: set the heights with ./mg tone so that floor at -21.5 is one shade below the walkways here too; map 1's three heights are the first to try. See that the high floor in the middle, up to 9 yalms, still looks right. Also in: G-7, F-8, I-9, H-10, I-10, J-10."),
]
json.dump({"format":"remapster-review-delta/1","summary":"The two maps fit: the four passages lie at the same places and are open on both, no floor is on both maps, and walls and canals look drawn by one hand. The main fault is the west tunnels of map 2: pale, as if nobody could reach them, though map 1 leads into them by an open way. The rest is small: pillars drawn in two ways, step lines in one hall only, and another tone for the same height.","new":new,"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r0, Toraimarai Canal

Both maps were looked at whole beside the game map, and the four passages from both sides.

## Unsure

- **The west tunnels of map 2.** The floor data of map 2 leaves them out, and the game map shows none of them. In 3D they are open and level with map 1's canal, and no door is listed. I take them as reached. The pictures cannot show an unseen barrier; a walk in the game from map 1 at (1088, 1184) would settle it. If it is shut, map 1 must change and not map 2.
- **Tone.** Map 1's heights were set by hand, map 2's were not. I ask map 2 to follow, since the canals read better on map 1. The other way round would fit the two maps as well.

## Findings

Two medium (both for the west tunnels), four low.
""")
