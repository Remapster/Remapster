import json
H=[
("one-storey",["cartographer","reviewer"],"One trim, palace, shows all floor. Main floor at 0 yalm; the side parts climb by ramps to an upper storey at 6 yalm, with four chambers whose lower part lies at 4 yalm. The two storeys overlap only at the balcony (see balcony). Every other level 1 and level 2 piece in brief.md (P4 to P8, P76, P77, P80, P81, P84, P86, P87 and all the small ones except P14) is a ceiling rib, a ledge, a door frame top, drifting light or part of a machine: no floor, no bridge, nothing to draw as crossing.",None),
("balcony",["cartographer","reviewer"],"P14 is real floor: the lip of a balcony at 6 yalm that looks over the hall below at 0 yalm. Its edge is a drop with a ledge. The lower floor runs on under it for about 1 map unit.",[252.5,350.5,259.5,355.5]),
("tower-machines",["cartographer","decorator","reviewer"],"In the middle of each of the five towers, at map units (128,240), (256,144), (384,240), (192,384) and (320,384), stands a square ring at about 1.4 yalm around an open shaft; a tall machine hangs in the shaft. The ring and the ways to it are in the trim, its corner posts, upper ring and most of the core are cut. The game map draws the chamber as plain floor. The speckled patches beside the ring are drifting light, not holes in a floor or walls. The data has invisible floor in the shaft; the picture shows none there.",None),
("warp-chambers",["cartographer","reviewer"],"The hexagonal chambers at the end of a short way from each tower, near map units (128,273), (223,144), (384,206), (226,384) and (354,384), have white gaps between their plates and a ring in the middle. The game map draws each as one hexagon of plain floor. The wall lines there are broken: follow the floor's outline.",None),
("central-corridor",["cartographer","reviewer"],"The corridor south from the great north hall, with its small hall and the lower corridor behind a door, is in the data and reached, but the game map does not draw it. It slopes down to about -4 yalm and ends at a closed door at the south end.",[251,232,261,287]),
("south-entrance-part",["cartographer","reviewer"],"Here the game map and the data differ. The game map draws two small chambers beside the way at (256,331) that the data does not have: there are closed gates. The data has a round chamber on each side of the south hall, at (240,352) and (272,352), that the game map does not draw. The trim shows the data's floor.",[236,327,276,360]),
("link-corridors",["cartographer"],"The short link corridors between the round chambers, and the ways through the door frames, get few or no wall lines at any cut height; the floor in the texture picture shows their sides. The black bars across the ways are the bottoms of door frames, not walls.",None),
("cut-height",["reviewer"],"The cut is low, 1.6 yalm over the floor, because the walls lean in over the floor's edge. It removes ceilings, arches and the upper part of pillars. The game map draws none of these.",None),
]
json.dump([dict(id=i,**{"for":f},text=t,**({"applies_to":{"box":b}} if b else {})) for i,f,t,b in H],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Surveyor's report, 34/16 Grand Palace of Hu'Xzoi, r0

## The trim

One trim, `palace`. No storeys lie over each other apart from the lip of one balcony, so one picture shows every floor.

- Cut 1.6 yalm over the floor. Ceilings, arches and the walls that lean in hid the edges of the ways; at 3 yalm the trim showed 95.8 % of its target, at 1.6 yalm it shows 99.3 %.
- The balcony over the south hall (P14 in the brief) is in the target, so that the cut keeps it.
- Marked as no floor: the ceiling ribs of the round chambers and great halls, everything over 6.7 yalm, the light that drifts in the air, and the machines in the five towers above their lower ring. The upper storey's floor lies at 6 yalm, under that limit.

Cover: passed. 99.3 % of the target and 98.8 % of all floor show. The list "Floor no picture shows" is empty.

Wall lines: the default settings are kept. Other cut heights and the tracing settings tried changed little.

## Remarks and findings

None on this map.

## Unsure

- `south-entrance-part`: the game map draws two small chambers that the data lacks, and leaves out two round chambers that the data has.
- `central-corridor`: in the data, but not on the game map. Whether players can walk it in the game is not proven here.
- `tower-machines`: whether players can step onto the ring is taken from the walkable data only.
- The no-floor mark over 6.7 yalm covers the whole palace and takes out 440 square map units, mostly tops of frames and ledges. I checked it by the heights and by samples, not piece by piece.
""")
