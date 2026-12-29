import json
p='scratch/draw.py'; s=open(p).read()
s=s.replace("'wall-t9b3b7'","'wall-2'")
for a,b in [('995,860','995,859'),('1053,860','1053,859'),('995,868','995,869'),('1053,868','1053,869'),('1020,895','1019,895'),('1028,895','1029,895'),('956,899','955,899'),('964,899','965,899'),('1084,899','1083,899'),('1092,899','1093,899'),('1020,960','1019,960'),('1028,960','1029,960')]: s=s.replace(a,b)
open(p,'w').write(s)
H=[]
def h(i,f,t,b,**k): H.append(dict(id=i,**({'for':f} if f else {}),text=t,applies_to={'box':b},**k))
D,R='decorator','reviewer'
h('machine',[D,R],'The broken machine, which the game map does not draw: a ring about 6 yalms high round a shaft, reached from the north part of the hall by a ramp that ends over the shaft. The outer circle is the drop from the ring to the south floor. The low plinth round it is a step and has no line. The four posts on the ring and the hanging parts are left out.',[1000,1044,1048,1098])
h('machine-pit',[R],'wall-2 is a pit (W-12), not a hole: the bottom is at -6 with no way on, and no floor of another map lies below. The walkable data does cover the bottom, so this is a judgement. The ramp is floor-L1; its sides are the pit line. The ring wall under the ramp is left out: it would be one crumb of 8 px.',[1008,1058,1040,1090])
h('hall-drop',[D,R],'The line across the hall is a drop of 4.5 to 5 yalms that the game map does not draw. No stairs down were found: people can only drop to the south part.',[971,1048,1077,1056])
h('south-part',[R],'The south part of the hall lies below the drop, so reach reports it as cut off. That is so in the data.',[963,1053,1085,1113],meant=True)
h('north-part',[R],'The map has no exits in the data; people come and go by teleporter. All rooms north of the drop hang together through their doorways.',[931,835,1117,1052],meant=True)
h('single-walls',[R],'The rooms and corridors stand 4 to 5 px apart, with short doorways between them. Each such gap is drawn as one wall line, as on the game map, with an opening of the true door width. The south wall of the north chamber is 2 px south of its floor edge for that, so that it meets door _22g.',[931,835,1117,963])
h('niches',[D,R],'The outer doorways of the side chambers, and the shallow niches of the other rooms, are left out: they are 2 to 4 px deep, lead nowhere, and the game map has none.',[927,832,1121,960])
h('south-arcade',[D,R],'One curve along the windows. The window piers and the terrace outside are left out.',[962,1086,1086,1116])
h('corridor-stairs',[D],'Stairs in the middle corridor: about x 1018 to 1030, y 917 to 939, climbing south from 0 to 4 yalms. Left as plain floor.',[1012,916,1036,940])
h('teleporters',[D],'Round teleporter platforms, about 1 yalm high or less, without a line: centres about (1024,864), (960,928), (1088,928), (981,1034) and (1066,1034).',[950,853,1099,1046])
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 74/7, round r0

First drawing. There were no remarks and no findings.

## Drawn
- Three chambers, their corridors and the great hall, as floor with built walls. No place is a room: people walk through all of them.
- Doorways at their true width (R-06), where the game map draws the corridors at full width.
- Two things the game map leaves out: the drop across the great hall, and the broken machine with its ring, ramp and pit.

## Moved on purpose
- Between two rooms the data has two walls 4 to 5 px apart. Each pair is one line, and corridors run up to it.
- The south wall of the north chamber is 2 px south of its floor edge, to meet door _22g.
- The south wall of the hall is one curve through the arcade.

## Left out
- Shallow niches, column feet, window piers, fallen columns, teleporter platforms and the machine's plinth.

## Reports
- `reach` names two islands. The map has no exits, and the south part of the hall lies below a drop. Both are marked as meant.
- `doors` names _22i, which lies in the floor and is no opening.
- `drops` still names the pit's inner step, fallen columns and column feet.

## Unsure
- Pit or hole: the walkable data covers the bottom of the shaft, but nothing leads on from there. Drawn as a pit.
- How people get back up from the south part of the hall: nothing in the data shows a way.
- The outer doorways of the two side chambers have a door frame. They are left out as niches, as no exit is in the data.
''')
