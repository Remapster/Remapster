import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"].update({"H-11":"only the auction house leader, straight and clear, and the square's south wall at the top edge","I-11":"empty paper below the square's south wall, as on the game map",
"K-10":"wall open at zmr4, only the very shallow way past it in a faint tone as E-07 allows, small blue arrow clear of everything"})
d["summary"]="A faithful, readable map of Port San d'Oria: both exits and every place can be reached, and names, rooms and levels agree with the data and the game map. The harbour's water now reaches the game map's east edge north of the hall's wall, and the dot of Cargo Room B stands clear of the dashed walls. One low blemish is left for compose: a pale patch in the water at the top of the hall's east wall."
d["remarks"]={"decorator:ships":"followed","decorator:harbour-water-east":"followed","decorator:cargo-b-dot":"followed"}
d["new"]=[{"role":"compose","cell":"J-5/b3","box":[1205,600,1254,690],"ids":["water.docks"],"severity":"low","category":"correctness",
"title":"The water's fade goes round the corner at the top of the hall's east wall",
"text":"water.docks has the shape remark harbour-water-east gives: east edge at x 1290 down to y 640, then at x 1254 along wall-tda7c3. compose fades the open edge, and its fade also reaches round the inner corner at (1254, 640). So a round pale patch lies in the water west of the wall's top, about x 1205 to 1254, y 600 to 690, nearly bare paper at the corner. The game map colours the water evenly up to the wall there. Right would be a fade that leaves the water beside the wall at full colour up to the wall's end and only fades the open edge north and east of it. The decorator cannot mend it within the remark, which rules out water east of the wall (handoff water-wall-top)."}]
d["changes"]=[{"id":"F005","status":"fixed","why":"The east edge of water.docks is at x 1290 north of y 640 and at x 1254 beside the wall, as remark harbour-water-east says; from y 384 to about 600 the colour holds to about x 1225 and is gone near x 1285, so the fade lies round the game map's edge. Airship Docks is clear of it. The pale patch left at the corner (1254, 640) comes from compose's fade and has a finding of its own for compose."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 232/0 (Port San d'Oria)

The map is faithful and readable. All three remarks are followed: the harbour's water goes out to x 1290 north of y 640, the dot of Cargo Room B is at (1048, 1152), and the airship lies at its dock as asked. F005 is fixed. One new low finding goes to compose: a pale patch in the water at the top of the hall's east wall, about x 1205 to 1254, y 600 to 690.

## Routes

- Northern San d'Oria to the dock: F-10, F-9, G-9, H-8. Open all the way, nothing raised.
- Dock to the airship pier and the Air Travel Agency: H-8, H-7, H-6, H-5, I-5. The barrels and the rope show that the strips beside the agency are blocked; the yard is reached through the agency. Nothing raised.
- Avenue to the north pier and its two jetties: H-5, H-4, H-3, G-3. Ends closed at the water, nothing raised.
- Avenue to the Rusty Anchor Pub: H-7, G-7. Door open, nothing raised.
- Dock to the auction square through Cargo Rooms A and B: H-9, I-9, H-10, I-10. Doors open at both ends; the ramps in the rooms have only their edges. Nothing raised.
- Dock to the gallery by the curved stair: I-9, H-9. Nothing raised.
- Northern San d'Oria to the auction square and the North Auction House: F-9, G-9, G-10, H-10. Nothing raised.
- Dock to Regine's Magicmart and the Residential Area: I-8, J-8, J-9, J-10, K-10. Nothing raised.
- Auction square to the Residential Area: I-10, I-9, J-9, J-10, K-10. Nothing raised.
- Dock to the east landing and the sill by the hall's wall: I-8, J-8, J-7. The narrow mouth at (1178, 1026) is the sill's, no fault.

## What I am unsure of

- **The pale patch.** It needs a choice by the editors: a change to compose's fade, or some water east of the wall below y 640, which remark harbour-water-east rules out.
- **Water west of the avenue.** It fades in the same way towards y 714 beside the avenue's wall (G-5). I raised nothing, as the game map's water also ends near there.
- **Leaders of Cargo Rooms A and B.** They cross two lines, one more than N-11 allows. I raised nothing: the game map leads them the same way, and I see no route from the west with fewer lines.
- **Magic shop.** The game map draws it as a larger square. The map has the smaller shape of the room's floor in the data, as the brief asks.
- **North pier.** The game map does not show it north of y 640. It is drawn because the data has it as floor. The brief lists this floor as out of reach, while the cartographer's handoff calls it floor players walk on, so its lines are at full strength (F-03).

Looked at and found fine: the doors, loose ends and drops the checks name. The agency's doors are hidden in its gold shape, the cargo doors are open in the shifted wall line, _6gs belongs to the airship, the loose ends stand at the open ends of ledges and walls, and the drops are crates, pillars, room fittings or the agency's own walls.
""")
