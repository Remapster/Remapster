import json
H=[
("tower-landmarks",["reviewer"],"The three Horutoto towers are drawn as the game map draws them, forked at the top and wide at the foot, at a smaller size so that the round floor and its door stay clear. The northwest and east ones stand right behind their round floor. The door of the southwest one opens north, and west of it a tower would block the way to F-11, so its landmark stands 26 px east and 32 px south of the round floor. The northwest one stands over the cliff line, as on the game map.",[714,470,1240,1400]),
("exit-names-moved",["reviewer"],"Three names could not stand by the way their stairs lead. Outer Horutoto Ruins (northwest) stands north of the tower with its arrow pointing up, though the stairs lead west: the coast is too close there. Outer Horutoto Ruins (southwest) stands on the bay, as no land near it has room, and Inner Horutoto Ruins stands east of the cliff; both have a leader to the round floor in place of an arrow.",[450,350,1770,1590]),
("outpost-leader",["reviewer"],"The leader of Outpost follows the one on the game map. It crosses the cliff line, a road and the edge of the outpost's own building.",[990,480,1115,812]),
("small-rocks",["reviewer"],"The game map has a small peak at most rocks of the field. Where the floorplan already has the rock's outline, that stands for it; only the peaks without an outline are hill stencils.",[680,530,1330,1410]),
("ledges-one-way",["reviewer","cartographer"],"The ledges in the field are up to about 15 yalms high. Nothing in the data here says whether people can jump down them, so they have no one-way arrows.",[688,684,1270,1172]),
("windurst-crest",["reviewer"],"The crest of Windurst at about (1545, 1370) on the game map is taken as an ornament and left out. The name The Federation of Windurst is there.",[1435,1265,1655,1480]),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, 115/0, r1

There were no remarks.

## Findings
- F002: the southwest Outer Horutoto Ruins has a leader to the round floor in place of its arrow.
- F001: farther west the large mountain ran over the plateau's upper left edge. Four separate peaks, where the game map has them, replace it, as on the north plateau; all their strokes end on the rock.

## Drawn
- Water: Bastore Sea with the south bay, and Pamtam Straits with the bay north of it, along the cartographer's coast and out to the edge of the map.
- Landmarks: three Horutoto towers, three stone tables behind the pit.
- Decorations: the roads (centre line read from the texture map, drawn 7 px wide; about 5 px in the game), four palms, the mountains on the two plateaus and the small peaks of the game map.
- Names: Bastore Sea, Pamtam Straits, Outpost, Starfall Hillock, The Federation of Windurst, and nine exits. The game map prints only the two East Sarutabaruta exits; the others come from exits.json.
- No stairs: the only ones lie under the field.

## Unsure
- Outer Horutoto Ruins (southwest) stands on water, the one label the check still reports.
- The southwest tower stands beside its round floor, not on it, to keep the door and the way west clear.
- The palm at the west ledge stands about 27 px southeast of its place on the game map, off the ledge.
- Whether people can jump down the ledges: no one-way arrows are drawn.
- The crest of Windurst is left out as an ornament.
- The reports still list the northwest tower on a wall line and the leaders: those of Outpost and Inner Horutoto Ruins cross a road and the cliff, that of the southwest Outer Horutoto Ruins its round floor's wall and the shore.
""")
