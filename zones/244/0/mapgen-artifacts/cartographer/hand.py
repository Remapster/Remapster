import json
H=[
("yard-rim-moved",["decorator","reviewer"],"The north rim of the sunken stables yard is drawn about 8 px further north than the street's edge, on the yard's own wall, so that the stables door _6s6 is an opening in it. On the texture the street reaches 8 px over the yard there.",[884,868,964,925]),
("yard-stair",["decorator","reviewer"],"The way down into the stables yard is the flight between the yard's south wall and Viette's terrace. It is open to the street at its west end and to the paved part of the yard at its east end. The line inside the yard is a parapet with a gap.",[895,935,960,975]),
("no-floor-l1",["reviewer"],"No floor-L1 is drawn: the level 1 pieces P4 and P18 are the street's rim over the yard, not a bridge, and are part of the street floor here.",[880,870,962,962]),
("stables-under-street",["decorator","reviewer"],"Room 443, the stables, lies under the street. Its thin outline on the plaza is no obstacle.",[875,810,948,900]),
("closed-blocks",["decorator","reviewer"],"Outlines with no floor in them are closed buildings of the game's map: three warehouses, the block east of Viette's, the west end of the Infirmary, the two sides of the north gate and the two square clock towers. The two towers need their landmark marks.",[690,560,1220,1290]),
("light-well",["decorator","reviewer"],"The narrow empty strip west of Viette's is an open shaft 12 yalms deep, not a building and not floor.",[912,960,970,1045]),
("lower-balconies",["decorator","reviewer"],"The forked outlines at the north-west, north-east and south-west are balconies far below the street. The game's map draws them, nobody reaches them, so they have no floor.",[680,725,1045,1265]),
("piers",["decorator","reviewer"],"Small closed squares are solid piers that carry arches: two at the north end of the plaza and two half way down the bridge. Reach reports them as islands; so it does the big pillar in the tower hall.",[805,752,950,1055]),
("tower-rings",["decorator"],"The game's map draws large rings round the tower, and a small square in the middle of the tower hall at about (1169, 1348). They are landmarks and are not in the drawing.",[985,1200,1700,1950]),
("court-ledges",["reviewer"],"The short free wall ends in the west court and on the temple's north side are ledges and parapets that stop where a flight of steps goes through.",[870,1095,1015,1200]),
("infirmary",["decorator","reviewer"],"Room 446 is one outline, open at the street door _6s8. The door _6sb is in a partition inside the room and is not drawn. The unreached strip behind the building's east side is drawn as street floor.",[880,1175,965,1257]),
]
json.dump([dict(id=i,**{'for':f},text=t,applies_to={'box':b}) for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
open('out/notes.md','w').write('''# Upper Jeuno, map 244/0, round 1

No notes or open findings were given.

## Drawn
- The town lies on one axis at 30 degrees; all walls are ruled along or across it. The rooms follow their walls, not the cloth linings.
- Room 452 takes in the back part behind door _6s2, which is the same building.
- All four exits are open. Nothing is drawn past the residential exit.

## Moved or left out on purpose
- The stables yard's north rim is moved about 8 px north, to put the opening at door _6s6.
- No upper level: pieces P4 and P18 are the street's rim over the yard.
- Left out: crates, planters, pedestals, porch edges, the two cranes, and the rings round the tower (landmarks).
- Drops of 1 to 2 yalms at planters, porches and crates beside the shops have no line.

## Unsure
- Room 446 is one outline although it has an inner partition with door _6sb; `doors` reports that door.
- The strips beside the warehouses in the east court are floor nobody walks; the game's map draws building there.
- The road to Batallia Downs is drawn for nearly its whole length, much longer than on the game's map; its label starts across it.
''')
