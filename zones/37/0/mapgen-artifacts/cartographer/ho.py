import json
b=lambda *x:{"box":list(x)}
R=["decorator","reviewer"]
json.dump([
{"id":"no-zone-line","for":R,"meant":True,"text":"The whole floor is one piece with no exit in the wall. The brief has no zone line here: people arrive at and leave from the round platforms by teleport. No opening in the outer wall is missing.","applies_to":b(700,560,1350,1485)},
{"id":"shaft-pits","for":["decorator","reviewer","editor"],"text":"The dark part of both shafts is a pit (W-12): no drawn floor below on this map, only the invisible squares the surveyor marked as no floor. In the 3D view the west shaft is black at its bottom; the east one is lighter, with stonework further down. I did not look at the other maps of the zone. If people can drop in and walk on below in either, it is a hole (data-hole) instead.","applies_to":b(770,1320,1280,1480)},
{"id":"shaft-rim","for":["reviewer","editor"],"text":"The sloping rim round each pit is drawn as floor, against the surveyor's reading (shaft-lobes). It falls about 1.7 yalms over 3.5, which people can walk, it joins the corridor floor outside the rails with no step, and the reachable data has it. Whether an unseen wall stops people in the game is not known. If one does, the pit should reach the outer wall.","applies_to":b(770,1320,1280,1480)},
{"id":"shaft-supports","for":R,"text":"Five supports stand against the outer wall of each shaft, three of them with beams to the ring. They are left out of the outline as narrow nooks (W-07), so the rim looks freer than it is. The decorator may show the three beams, at about 210, 330 and 90 degrees from the ring (0 east, clockwise).","applies_to":b(770,1320,1280,1480)},
{"id":"round-platforms","for":["decorator"],"text":"The ring round each platform (outer radius 32 px, inner about 24, middles (864,1395) and (1184,1395)) is an ornament: inside it is level floor. The brief has teleporter_b at the west one and map_to_a and the arrival at the east one. The lines from y 1280 on are rails; the way between them climbs from -73 to -71.6 as a ramp, without steps.","applies_to":b(830,1280,1220,1430)},
{"id":"outer-gates","for":["decorator","reviewer","editor"],"text":"The shallow bays in the outer walls, and the straight ends at (1184,566), (1342,724) and (706,1044), are gates with a door panel, and the data has no door, exit or passage there. They are drawn shut (E-01), after the surveyor's reading. Not checked in the game.","applies_to":b(700,560,1350,1170)},
{"id":"inner-gates","for":R,"text":"Seven gateways join the halls and corridors. Each is open 24 px (3 yalms), the clear width of the arch in the 3D view. The door box of _110 at (864,1204) is 46 px, but its ends stand inside the pillars, so the doors report calls it narrow. Its panel is the only one standing in the 3D data; it opens, so it is drawn open.","applies_to":b(832,700,1216,1210)},
{"id":"door-11q","for":["reviewer"],"text":"_11q is a point 1 yalm wide and without height in the middle of the west platform, so probably the teleporter and no door. No wall belongs there.","applies_to":b(856,1388,872,1404)},
{"id":"ledges-no-arrow","for":["decorator"],"text":"The seven ledges in the three halls each have a ramp back up in the same hall, so no red arrow (E-09). The data has unseen walls along them, stopping people both ways. All the ramps are smooth: no stairs on this map.","applies_to":b(720,580,1220,1016)}
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Cartographer, 37/0 (Temenos), round r0

First drawing. No remarks and no findings were open.

## Drawn
- Four halls, the east chamber, two corridors and two shafts, all built walls and laid floor.
- Seven inner gateways, open 24 px each. The outer gates are shut.
- Seven ledges: three in the north-west hall, two beside the ramp in the north-east hall, two beside the ramp in the south-west hall. They cover every line in stops.geojson.
- Both shafts from one drawing, 320 px apart (T-07): outer wall, rim, pit, and the way with its round platform on floor-L1.

## Moved or left out on purpose
- Lines across the gateways: they are the edges of the sills.
- Slight bulges in the north and west walls of the north-west hall, small jogs at gates and in the east chamber, and the shaft supports (W-07).
- Traced lines inside the rings (feet of the supports, below the platform), and the one across the east way at y 1334, where the drawn corridor floor ends.
- The east corridor's walls stand 5 px outside the traced ones, at the edge of the walkable floor, as in the west corridor.
- Several traced lines are joined into one wall, so the drawing keeps only some of their ids.

## Unsure of
- The shaft rims: floor here, by slope and data; the surveyor reads them as no walking ground.
- Pit or hole: I found no drawn floor below on this map and did not look at the zone's other maps.
- The outer gates: shut by the data, not checked in the game.
- The way and disc of each platform have no picture; they come from the floor data.

## Checks
- `lint` and `drops`: nothing found.
- `reach`: one island, the whole map, as there is no zone line; marked as meant.
- `doors`: _110 narrow and _11q without a wall; both explained in the handoff.

## Outside the sandbox
- One command listed the names in the zone's run folder (`ls ../..`), outside the sandbox. No file there was read or written.
""")
