p='scratch/build.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("floor('M986,576 L998,576 L998,657 L986,657 Z')","floor('M986,588 L998,588 L998,657 L986,657 Z')\nfloor('M986,576 L998,576 L998,588 L986,588 Z','context')")
r("'M986,576 L986,656'","'M986,588 L986,656'"); r("'M998,576 L998,656'","'M998,588 L998,656'")
r("(988,761),(974,761),(971,764),(971,778),(974,781)","(988,761),(977,761),(973,765),(973,778),(976,781)")
r("(963,761),(957,761),(953,765),(953,771),(957,775),(963,775),(967,771),(967,765)","(963,761),(956,761),(952,765),(952,771),(956,775),(962,775),(966,771),(966,766)")
open(p,'w').write(s)
import json
b=lambda *a:{"box":list(a)}
H=[
("arena-beyond-game-map",None,"The trap room, lower corridor, arena and north corridor (everything north of about y 904) are not on the game map. They are drawn from the pictures on purpose.",b(908,572,1076,904)),
("terrace-passage",None,"The north terrace (72 yalm) lies over the passage that runs from the north bridge to the north corridor. The passage is dashed (walls-hidden); the arena wall crosses above it at y 656. The way is open below, and the gap in the terrace edge at y 697 is door _479 under the terrace, not a way onto it.",b(980,650,1004,720)),
("trap-room",None,"The trap room (72 yalm) lies over the south end of the lower corridor (56 yalm), whose dashed walls show under it. The room has no level way north: its closed north wall is right. The trap floor (door _478, 987-997 by 861-867) drops to the corridor, so a landmark there would help.",b(976,848,1008,880)),
("ramps",None,"The open ends in the arena are right. Outside the ledge the long ramp climbs along the wall to the terrace; the strip x 925-933 (east: 1051-1059) is a second ramp from the ground up to the bridge end, open at its north end near y 706.",b(910,664,1074,750)),
("steps-south",None,"South of the middle platform the ledge at y 773 is the front of a block about 59.5 yalm high. People walk round its sides: its short ends at y 767 and the opening at x 984-1000, y 781 are meant.",b(970,752,1014,784)),
("open-bridges",None,"One walks under the east and west bridges and the two spurs. Only their edges are drawn; the short pieces of bank under their ends are left out, because a dash there looks like a wall across the bridge.",b(925,728,1059,778)),
("nests",["decorator","reviewer"],"Left out: the six nests on the south half of the arena wall and the buttresses under the long ramps. The floor runs on under the nests. They could be landmarks or decoration.",b(912,680,1072,816)),
("channels",["decorator","reviewer"],"The floor is open at the two sunk channels (x 976-982 and 1002-1008, y 781-814) for water at about 55.4 yalm. Until water is drawn they show as plain paper. Fire bowls stand in them.",b(974,779,1010,816)),
("open-ends",None,"The corridor goes on past the data to the east (y 1178-1190), as on the game map, and to the north (y 576). The brief lists no exits; both ends are open and fade on purpose.",b(984,574,1062,1192)),
]
L=[]
for i,f,t,a in H:
    d={"id":i,"for":f or ["decorator","reviewer"],"text":t,"applies_to":a}; L.append(d)
json.dump(L,open('out/handoff.json','w'),indent=1)
open('out/notes.md','w').write('''# 151/4 Castle Oztroja, round 1

No notes and no findings to answer.

- Halls, four rooms and entrance corridor: the game map's composition, on the traced lines. Pillar nooks are ruled straight; room corners are cut as on the game map.
- North of y 904 the game map has nothing: trap room, lower corridor, arena and north corridor come from the pictures.
- The arena wall is one circle (radius 80 px); its small bulges at the bridge ends are left out.
- Left out: nests, buttresses, fire bowls, the parapet's inner line, the banks under the open bridges.
- All floor is on floor-L0, the only level the brief has, also the bridges, the terrace and the trap room.

Unsure:
- Whether both corridor ends (north, y 576; east, x 1024) are ways to other maps. The brief lists no exits. East of x 1024 the floor follows the game map only.
- The buttresses under the ramps are real slopes; one could argue for drawing them.
- The parapet and the trap room's north wall cross dashed ways that run below them.
''')
