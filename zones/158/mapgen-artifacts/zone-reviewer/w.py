import json
N=[]
def f(m,role,cell,box,ids,sev,cat,title,text):
  N.append(dict(map=f"158/{m}",role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text))
f(1,'decorator','H-3',[850,370,1200,450],[],'medium','missing','The name Tenth Floor is missing',
 'The game map prints "~Tenth Floor~" under its title, at about (1024, 413). Maps 158/2 and 158/3 carry their "Eleventh Floor" and "Twelfth Floor" from the same place; this map has only "Elevator". Right: a label "Tenth Floor" of type place there, without the tildes, as on 158/2 (its floor.eleventh).')
common=' All six maps show the same pale stone of one tower, on floor and walls (texturemap and 3D view), and 158/1 and 158/3 draw it as laid floor with built walls. W-02 names a tower as laid stone, and Z-01 asks for one hand. Right: the floors as rm-f-floor_built and the walls and ledges as rm-s-wall_built, with the clean curves the game map draws.'
f(2,'cartographer','H-8',[774,774,1274,1274],['floor-1','floor-2','floor-3','floor-4','wall-1','wall-2','wall-3','wall-4','wall-5','wall-6','wall-7','wall-8','wall-9','wall-10','wall-11','wall-12','wall-13','wall-14','wall-15','wall-16','ledge-1','ledge-2','ledge-3'],'medium','wrong','The eleventh floor is drawn as a cave',
 'The floor is natural ground, darker at its edges, and the walls are uneven, so going up from 158/1 or down from 158/3 looks like entering a cave.'+common+' The holes keep their data-hole mark. Also in: F-6, G-7, I-6, F-9, I-9.')
f(4,'cartographer','H-8',[970,970,1080,1080],['floor-1','wall-t282ce','wall-1'],'medium','wrong','The ramp is drawn as natural ground with uneven walls',
 'The ramp has natural floor and a wobbly outline, almost a square with round corners; the game map draws two clean circles.'+common+' wall-1 keeps its data-pit mark.')
f(5,'cartographer','H-8',[970,966,1124,1078],['floor-1','floor-3','wall-tb3560'],'medium','wrong','The ramp and its foot passage are drawn as natural ground with uneven walls',
 'The ring and the passage are natural floor with uneven walls, while the shaft in the middle is built.'+common)
f(6,'cartographer','J-8',[974,832,1600,1168],['floor-1','floor-2','wall-1','wall-2','wall-3','wall-4','wall-5','wall-6','wall-7'],'medium','wrong','Hall, corridors and ramp are drawn as a cave',
 'The hall, its corridors and the ring are natural ground with uneven walls; only the doorway and the shaft are built.'+common+' Also in: H-8, I-8, K-7, L-7, L-8, I-9, J-9, K-9.')
f(5,'cartographer','H-8',[1004,1004,1044,1044],['floor-2','wall-t69881'],'medium','wrong','The open shaft inside the ramp is drawn as floor',
 'The middle of the ramp is an open shaft with a low rim, and the walked floor at its foot lies at -19 yalm, far below the upper turns. 158/6 shows the same shaft of the same kind of ramp as a hole (its wall-8, data-hole), and 158/2 and 158/3 fill theirs too. Here it is a patch of darker floor in a closed wall. Right (W-11): take floor-2 out and mark the closed outline data-hole="1", as on 158/6.')
ramp=' Seen in 3D the ground is one smooth slope without a single step, and F-08 leaves such a ramp as plain floor. The game map draws no steps on it either. 158/6 leaves its turn of the ramp plain, so the maps also disagree. '
f(1,'decorator','F-9',[775,1159,1273,1273],['stair-west-1','stair-east-1','stair-warp-1'],'medium','wrong','Step lines on smooth ramps',
 'The two round ramps in the south have step lines all the way round.'+ramp+'Right: take out the lines numbered stair-west-1 to -36, stair-east-1 to -48 and, on the short slope up to the platform in the north-west hall, stair-warp-1 to -4. Also in: G-9, I-9, J-9, F-6.')
f(2,'decorator','I-6',[774,776,1274,1274],['stairs.ne-1','stairs.se-1','stairs.sw-1'],'medium','wrong','Step lines on smooth ramps',
 'Three of the four round chambers have step lines.'+ramp+'Right: take out the lines numbered stairs.ne-1 to -36, stairs.se-1 to -36 and stairs.sw-1 to -12; the ledges between the turns stay. Also in: J-6, F-9, I-9, J-9.')
f(3,'decorator','I-6',[1158,832,1216,1216],['north-east-stair.steps','south-east-stair.steps'],'medium','wrong','Step lines on smooth ramps',
 'Both ways down to 158/2 have step lines.'+ramp+'Right: take out these two shapes; the ledges and the fading ends show the way down. Also in: I-7, I-9.')
f(4,'decorator','H-8',[973,973,1076,1074],['stair-1'],'medium','wrong','Step lines on a smooth ramp',
 'The ring has step lines all round.'+ramp+'Right: take out the lines numbered stair-1 to stair-36.')
f(5,'decorator','H-8',[973,970,1076,1076],['stairs-spiral'],'medium','wrong','Step lines on a smooth ramp',
 'The ring has step lines all round.'+ramp+'Right: take out stairs-spiral.')
f(6,'decorator','I-8',[1091,1005,1131,1043],['stair-1','stair-2','stair-3','stair-4','stair-5','stair-6','stair-7','stair-8','stair-9','stair-10','stair-11'],'low','wrong','Step lines on the smooth slope of the corridor',
 'In 3D this stretch of the corridor is a smooth slope of about 3 yalms, no stairs, so F-08 leaves it plain floor. The game map draws only one line across at each end of it, no steps. Right: take these lines out, together with the step lines on the ramps of 158/1 to 158/5.')
f(5,'cartographer','H-8',[970,966,1124,1078],['floor-1','floor-3'],'low','design','The ramp is far lighter than the same ramp on the other maps',
 'The ring and passage are nearly white here, while 158/4 and 158/6 show the same kind of ramp, over much the same heights, in the plain floor colour. A player takes it for another kind of place. Right: set the heights of the map so that the ring has the plain tone (./mg tone 158/5 shows them). Look at it after the shaft is a hole, which may settle it.')
t='The faint line round the tower is the same landmark on all six maps. 158/1, 158/2, 158/4 and 158/5 draw it at half opacity (data-unreached="1"), as pale as the game map has it. Here it lacks that mark and stands out about twice as strong. Right: the same mark and look as on 158/2.'
f(3,'decorator','H-4',[489,484,1560,1552],['tower-outline'],'low','design','The tower outline is stronger than on the other maps',t)
f(6,'decorator','H-4',[490,490,1562,1560],['tower-outline','tower-outline-east'],'low','design','The tower outline is stronger than on the other maps',t)
f(3,'decorator','F-10',[795,1214,834,1253],['warp-step','warp-platform'],'low','design','The raised platform is drawn otherwise than on 158/1',
 'The south-west chamber here and the north-west hall of 158/1 hold the same raised platform with a short slope between two low side walls; in 3D they look alike. 158/1 draws it as a round platform open towards the slope (its ledge-t2dda8), which is its true shape. Here it is two closed circles, so the way up looks shut. Right: one drawing on both (Z-01), the one of 158/1, turned so that it opens to the north-east, without step lines.')
json.dump({"format":"remapster-review-delta/1","summary":"The six maps fit where they meet: every turn of the ramps goes on at the same place on the next map, and the way out is open. They do not look like one hand: two maps are drawn as laid stone and four as a cave, smooth ramps have step lines on five maps, and one shaft is floor on one map and a hole on the next. Map 158/1 lacks the name of its floor.","new":N,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write('''# Zone review r0, zone 158

16 findings: 11 medium, 5 low. The passages between 158/1, 158/2 and 158/3 were followed on the drawings, by heights and position; they agree.

## What I am unsure of

- **Laid or natural stone.** The ground is the same pale stone on all six maps, without joints. I chose laid, because the style guide names a tower as laid stone and the game map draws clean curves. If the editors see it as natural, 158/1 and 158/3 must change instead.
- **Ramps.** They look smooth in 3D, and the heightmaps are too coarse to rule out very low steps. passages.json calls some of them stairs.
- **The lift.** 158/1 names it "Elevator". A lower gate of it (_4e3) stands at 115 yalm over the shaft of 158/4, whose ramp ends at 113; the last turn above belongs to 158/1. So I did not ask for the name on 158/4. An editor who knows where the lift stops may want it there.
- **Shafts.** 158/4 has a pit and the others holes: no walked floor shows under 158/4 in the data. On 158/1 the middle of the south-east ramp is unfilled inside a closed line; its floor joins the entrance at the same height, so I left it.
- **Foot of 158/4.** The ramp starts at 48 yalm with no floor below it in the data, and nothing says how people go on to 158/5. These lie elsewhere in the zone, so it may be a warp.
- **Corridors of 158/6.** Five end where the data ends, with no exit known, and the game map does not draw them or the hall. I raised nothing.
''')
from collections import Counter
print(len(N),Counter(x['severity'] for x in N))
import re
txt=open('out/review-delta.json').read()+open('out/report.md').read();print(re.findall(r'\bart\b',txt))
for x in N:
  s=open(f"maps/{x['map'][-1]}/drawing.svg").read()+open(f"maps/{x['map'][-1]}/decor.svg").read()
  print(x['map'],x['cell'],[i for i in x['ids'] if f'id="{i}"' not in s])
