s=open('scratch/draw.py').read()
a="  return o[:-1] if o[0]==o[-1] else o\next="
assert a in s
s=s.replace(a,"""  o=o[:-1] if o[0]==o[-1] else o
  import math
  i=0
  while i<len(o):
    p,q,r=o[i-1],o[i],o[(i+1)%len(o)]
    u=(p[0]-q[0],p[1]-q[1]);v=(r[0]-q[0],r[1]-q[1]);a,b=math.hypot(*u),math.hypot(*v)
    if min(a,b)<13 and max(a,b)<16 and math.degrees(math.acos(max(-1,min(1,(u[0]*v[0]+u[1]*v[1])[path]))))<82: print('spike',q); o.pop(i)
    else: i+=1
  return o
ext=""")
open('scratch/draw.py','w').write(s)
import json
H=[
("crag-floor",["decorator","reviewer"],"The Crag of Mea stands here and nothing of it is in the drawing on purpose: plain floor runs under it, with no wall round its foot, because it is a landmark and the game map draws it as one shape. In the data its solid foot is the square 1120-1216, 672-768, four corner feet of about 16 px at (1109, 661), (1227, 661), (1109, 779), (1227, 779), and a narrow arm north to (1168, 590). Without the landmark this spot looks empty.",[1084,584,1252,804]),
("sunken-road",["decorator","reviewer"],"The light road of the game map is the bed of a dry, sunken channel. Its banks are real drops of about 3 to 9 yalm, so they are drawn as ledges, though the game map shows only the road. The lines end free where the banks run out into the slope. The gaps at (881, 685), (914, 720), (976, 844) and (879, 973) are natural crossings, with the channel closed at each side. The banks are drawn about 2 px outside their true place, so that the bed stays visible.",[832,576,1024,1056]),
("closed-channel-piece",["reviewer"],"This piece of the channel has steep banks all round in the height map, so it is drawn closed. The walkable data still counts it as reached. I could not tell where people get out.",[868,686,914,732]),
("low-outcrops",["reviewer","decorator"],"All over the plain lie some 200 short rock steps, mostly 6 to 20 px long and 2 to 4 yalm high, repeated with the terrain tiles. People walk round both ends. They are left out on purpose, also the traced ones (such as wall-tbe5a5, wall-t5c750, wall-taa9da): the game map shows none and they would read as stray marks.",[740,560,1300,1160]),
("narrow-passes",["reviewer"],"The narrowest places of the passes are 4 to 5 px wide in the data. They are widened to about 11 px there, so that the two wall lines do not close them.",[700,340,1450,1640]),
("west-tunnel",["decorator","reviewer"],"A covered way that ends blind, with no exit. The game map does not draw it, but players reach it.",[612,672,680,708]),
("ahropahgo-rock",["decorator","reviewer"],"The large areas inside the walls of Ahropahgo Pass, and the closed shapes in the canyon, are rock that nobody walks. The game map fills them with mountains; without those they look like empty paper.",[740,1130,1370,1560])]
json.dump([dict(id=i,**{'for':f},text=t,applies_to={'box':b}) for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Tahrongi Canyon, 117/0, round r0

There were no remarks and no findings.

## What I drew
- One floor for the canyon and its passes. Its edge is the foot of the cliffs, taken from the walkable data, smoothed and simplified. The walls run along the same points and keep the ids of the traced lines they follow; short traced lines are joined into longer ones.
- The way past the exits to Meriphataud Mountains, East Sarutabaruta and Buburimu Peninsula, about as far as the game map draws it.
- The covered way to the Maze of Shakrami, and the blind one in the west.
- The banks of the sunken channel that the game map shows as a light road (surveyor's note road-lines: I checked the heights, and they are real drops).

## Moved or left out on purpose
- The narrowest places of the passes are widened from 4 to 5 px to about 11 px.
- The banks of the channel are moved about 2 px outward.
- The Crag of Mea has no wall round its foot: plain floor lies under it for the landmark.
- Traced lines on the cliff tops, on the far cliffs and round the posts of the Crag are left out.
- Some 200 low rock steps on the plain, 2 to 4 yalm high, are left out, though the style guide gives every drop over about 1 yalm a line. The game map shows none of them.

## Not sure
- Whether the editors want those low rock steps drawn.
- Whether the foot of the Crag should have a wall as well as the landmark.
- The channel piece at (868-914, 686-732) is closed all round. The walkable data counts it as reached, so there may be a way out that I did not find.

## Checks
- `reach`: all 4 exits reachable, no island.
- `lint`: 12 loose ends, all where the channel's banks run out.
- `drops`: still lists many drops with no line. The ones I looked at were trees, the Crag and its posts, parts of the cliff faces and the low rock steps. I did not go through the whole list.
""")
open('out/replies.json','w').write('[]\n') if False else None
