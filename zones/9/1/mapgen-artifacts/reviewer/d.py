import json
d={"format":"remapster-review-delta/1",
"summary":"The map is right and usable. From the Beaucedine passage a player goes through the east, south, west and north wings in turn, by the ledges in the round hall, and over the bridge to the lift; I traced that way on the drawing and nothing shuts it. Walls, openings, passage and exit label fit the data and the game's map. Only two blemishes are left.",
"notes":{},
"coverage":{
"H-7":"north wing: four rooms, their doors and alcoves fit the heights; both lower rooms open to the hall; clean",
"I-7":"the passage and its corner fit the floor; pilasters left out as they should be; clean",
"J-7":"the passage runs straight, both walls whole; the climb is under one step or so of tone, so its even colour is fine",
"K-7":"open at z090 and fades to the east as on the game's map; arrow and label clear and spelled as printed there; the turn north past the zone line is left out, accepted",
"G-8":"west wing: four rooms, doors and both ways to the hall open; clean",
"H-8":"ledges, bridge, ring, pit and lift fit the heights; the 3D view shows parapets and a real pit; the dashed arcs are the shaft wall under the ledges, as the rules have it; two wall ends poke out, see the finding",
"I-8":"east wing: four rooms, passage door open; the north-west room has no way to the hall in the data either; clean",
"H-9":"south wing: four rooms, doors and both ways to the hall open; clean"},
"new":[
{"agent":"cartographer","cell":"H-8/a1","box":[980,980,1070,1068],"ids":["wall-tf40b9","wall-tf060a","wall-tf4a2a","ledge-t75f54"],"severity":"low","category":"design",
"title":"Sharp wall tips and one line end poke out at the hall's ledges",
"text":"Where two wings meet at the hall, wall-tf40b9 (984, 984), wall-tf060a (984, 1064) and wall-tf4a2a (1064, 1064) end in one very sharp point, whose drawn tip runs about 2 px past the rim as a black spike on the ledge. In the height map the wall between the wings is blunt there and its sides are curved. A short flat end of 2 to 3 px in place of the single point would do. At (1066, 986) the end of ledge-t75f54 pokes about 1 px through wall-t675ca to the outside: end it on the middle of that wall's line."},
{"agent":"data","cell":"K-7/a3","box":[1541,856,1747,945],"ids":["exit.zone_line:z090"],"severity":"low","category":"correctness",
"title":"exits.json spells the zone Beaucidine",
"text":"exits.json and the brief have \"Beaucidine Glacier\" for zone 111; the game's map prints \"Beaucedine Glacier\". The label on this map is already right, since the decorator took the printed name. The zone name in the data should be put right, so that other maps do not take the wrong spelling."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/notes.md','w').write("""# Notes on review 1, map 9/1

- The walkable data has a floor at about -0.6 to -0.8 yalm right across the pit in the round hall, and the game's map draws a plain disc. The 3D view shows ledges with parapets, one bridge and an open pit 16 yalms deep, and the drawing follows that. Whether people can cross the pit in play is not known. If they can, the hall should be one plain floor as on the game's map. Someone who can look in the game should settle it.
- The map holds up without that answer: the drawing gives a whole way from the exit to the lift, through the east, south, west and north wings in turn, by the ledges.
- The dashed arcs over the ledge mouths follow the rules (a wall running on under a deck). At a small size a player may take them for a barrier. Not raised.
- The lift circle is not on the game's map. It helps, since the bridge leads to it.
""")
