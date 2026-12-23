import json
L=[
("tunnels",["decorator","reviewer"],"The covered streets between the squares run at 0 yalm. Under each upper walkway they are dashed, and the walkway's two edges cross them as solid lines on purpose: they are deck edges over the way below, not shut gates.",[949,781,1227,1395]),
("niches",["decorator","reviewer"],"The three small dashed boxes are closed gate niches at street level under the upper walkway: (871, 1206), (1293, 1206) and (1037, 1462). They lead nowhere and carry no solid line on the walkway.",[871,1206,1305,1482]),
("stairs-open",["decorator","reviewer"],"Lines that end free inside the squares are the sides of stairs up to the 6 yalm walkway or of ramps. The free ends are the stairs' foot and head and stay open.",[883,627,1395,1549]),
("houses-no-floor",["decorator","reviewer"],"The three houses, two in Chocobo Alley and one in Galeserpent Square, are outlined blocks with no floor in them, each with a corner recess open to the street. The game map fills them yellow.",[934,1171,1261,1261]),
("moat",["decorator","reviewer"],"The moat in both gate yards is cut out of the floor and needs its water. The thin line at (938, 749) and (749, 938) is where the ramp goes under the water.",[736,736,1011,1011]),
("fountains",["decorator","reviewer"],"Floor runs on under the fountains and shallow channels of Flameserpent and Springserpent Squares, as none of it is a drop from the street but the open basin at (941, 1453). That basin and part of its square lie under the three awnings the game map draws in yellow; they need the landmark to make sense.",[883,627,1293,1549]),
("bastion-tower",["decorator","reviewer"],"The game map's yellow tower at the Bastion's corner stands on the walkway with walkable floor inside. It is not drawn as walls, so the walkway stays open through it.",[864,864,909,909]),
("hall-chamber",["decorator","reviewer"],"The east chamber of the Hall of Binding is outlined without floor: it is a deep pit nobody walks. Only the catwalk to x 1520 is floor, and its end is closed as a drop. The wall across the hall at x 1407 is in the data and not on the game map.",[1353,646,1572,762]),
("balconies",["decorator","reviewer"],"Nine small bays on the outer walls are walkable balconies that the game map leaves out.",[854,1056,1322,1532]),
("gate-pillars",["reviewer"],"The two small closed boxes inside Victory Gate are its pillars. They hold floor nobody reaches.",[1434,922,1453,998]),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,t,b in L],open('out/handoff.json','w'),indent=1)
open('out/notes.md','w').write("""# Al Zahbi, 48/0, round 1

No notes and no open findings. The drawing is made by `scratch/build.py`, on the traced lines.

Kept from earlier runs
- F001: the hall chamber's north wall is whole, x 1457 to 1572.
- F003: the edge at y 883 is whole, x 1146 to 1453 (a deck edge is its own piece).
- F004: the niche edges at x 871 and x 1049 are dashed; nothing solid stands in those walkways.
- F005: the edge at x 1293 runs to y 1274 and meets the square's south edge.

Left out or straightened on purpose
- Bumps of 3 px on the outer walls, crates, stalls, the fountains' pits and pillars, and the shallow alcoves behind the channels.
- Gate frames at the tunnel mouths: tunnel walls run straight.
- The recess of 6 px where the hall drops to its chamber (x 1451) is drawn straight at x 1457.
- The rock at the bottom of the hall's chamber.

Unsure
- The fountain basin at (941, 1453) to (979, 1491): the data flags water, the game map shows awnings. Drawn as floor.
- Where the stairs meet the walkway the last px of their side lines follow the game map.
- The passages the brief lists behind doors are drawn as street, as on the game map, not in `interiors`.
- `doors` still names gate leaves: those crossed by a deck edge above, and the two posts beside the footbridge gate at (1066, 909). The ways themselves are open.
""")
