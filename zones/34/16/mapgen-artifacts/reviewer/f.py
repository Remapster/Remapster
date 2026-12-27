import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map follows the data closely: all ways and the 27 doors are open, walls join, ramps have their ledges and the five towers match the game map. One thing to change: the hall below the south balcony, which no way leads to, is drawn like floor people can walk to."
d['new']=[{"role":"cartographer","cell":"H-11/b3","box":[944,1392,1104,1440],"ids":["floor-15","wall-110"],"severity":"medium","category":"design",
"title":"The hall below the south balcony looks reachable",
"text":"The hall at 0 yalm round the balcony, with its round chambers at (960,1408) and (1088,1408), has no way in: svgq reach lists it as an island, the handoff lower-south-hall says no walkway leads to it, and in 3D the openings of the round cells above it, at about (1004,1398) and (1043,1398), are windows with a sill, 6 yalm up. The game map leaves it out. It is drawn with full lines, so a player looks for a way that is not there. F-03 asks for such a part to step back: put data-unreached=\"1\" on floor-15 and on the hall's own walls. wall-110 is one line for the hall above and the hall below, so split it first: only the part from (1011,1404) by (1008,1401), west, south and east round to (1040,1401) and (1037,1404) gets the mark. The rest of wall-110 and the balcony's edge wall-113 keep full lines, as people stand there. The shape itself is right. If you have proof that players can drop from the balcony, say so instead: then the hall keeps full lines and the decorator sets a red arrow at (1024,1421), pointing south (E-09). Also in: G-11, I-11."}]
d['coverage']['G-11']="round corner of the south hall joined; the west round chamber of the hall below the balcony is part of the finding in H-11"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 34/16

One finding, for the cartographer: the hall below the south balcony has no way in and should have paler lines (F-03).

What I am unsure of, for the editors:

- **Drop from the balcony (1024,1421).** There is no railing in 3D and the hall lies 6 yalm below. The data does not show whether players can drop. I took it as not reachable, as no way leads back up and the game map leaves the hall out. If they can drop, it needs a red arrow and full lines.
- **South end of the central corridor (1024,1146).** It ends at a large shut door with a crystal on it. The brief lists no exit or passage there, so the wall is closed. If it is a way out, it has to be opened.
- **No exits at all.** The brief lists none for this map, so nothing shows how players get in or out.
- **Second hexagonal chamber of each tower.** The game map draws two at each tower, the data has floor for one. Leaving the other out follows F-04. The same goes for the small closed chambers the game map draws beside the west, east and south chambers.
- **Shaft round the tower machines.** The surveyor and the cartographer report an open shaft with invisible floor over it. It is drawn as plain floor, as on the game map, and not as a pit (W-12). I left that as it is.
- **Core squares and rings.** The game map draws neither. I raised nothing against them, as they show real things at their place.

The tools' other lines are no faults: the 10 loose ends are ledges that stop where a ramp starts, the 14 stubs are narrow door frames, and the drops without a line that I looked at lie at the machines, the hexagons' plates and the walls' feet.
""")
