import json
p='out/handoff.json';h={e['id']:e for e in json.load(open(p))}
DR=['decorator','reviewer']
h['pit-floor']['text']="The three dark areas in the hall are one pit at -64, 16 yalms under the platforms at -48, marked data-pit (W-12). No way down was found in the data, and no other map's floor was found below. It is drawn in three closed parts, because the platforms and bridges reach from wall to wall. The hall's outer wall beside a pit is part of that pit's closed line. The game map draws the hall as one plain square. Piers and lift bases in the pit are left out."
h['stair-heads']['text']+=" Kept as settled in F001. By F-04 and Z-02 the walk could instead be left to map 9/14, with only a short fading way past each stair: the reviewer may want to decide this again."
h['west-crossing']['text']=h['west-crossing']['text'].replace('It fades out east of that','The way past it now runs to x 896, about as far as the game map draws it, and fades out')
h['west-crossing']['text']=h['west-crossing']['text'].replace('as the east one does west of x 1216','as the east one does from x 1216 to 1154')
h['lifts']['text']='The two round platforms, centres (960, 896) and (1088, 896), are the lifts to maps 9/12 and 9/13. They are plain platforms and need the label "Elevator" (E-10), no landmark.'
def box(i,t,b,f=DR,**k): h[i]={'id':i,'for':f,'text':t,'applies_to':{'box':b},**k}
for i,b,x in(('wall-ledge-west',[900,908,912,920],'(906, 914)'),('wall-ledge-east',[1139,921,1151,933],'(1145, 927)')):
    box(i,'The brief lists a way to map 9/13 at '+x+'. The view of the whole zone shows only a solid wall with a ledge there, over the pit: no opening, so none is drawn.',b,['reviewer'],meant=True)
S=['decorator']
box('stairs-hall','Stairs, drawn as plain floor: a flight at each side of the middle platform, about x 967 to 982 and x 1066 to 1081, y 955 to 991, climbing outwards; the two side stairs, about y 1018 to 1037, climbing south; and on the walk along the south wall a flight from each side up to the middle, seen in the whole-zone view only.',[902,955,1146,1082],S)
box('stairs-west','Stairs, drawn as plain floor: long flights in the upper west corridor (climbing south from -48, then east to -16) and in the stair corridor (going down from about y 960 to -64). See the hall and pit trims for where they start and end.',[691,762,845,1037],S)
box('stairs-east','Stairs, drawn as plain floor: long flights in the east corridor, climbing south from -48 and then west to -16, the mirror of the west one.',[1216,762,1325,1005],S)
box('corridor-tone','The west and east corridors climb from -48 to about -16 but compose gives them the plain colour, while the short bridge piece at (832, 992) comes out a little lighter. Other tone heights did not change that. It is not in the drawing.',[723,723,1325,1005],['reviewer'])
json.dump(list(h.values()),open(p,'w'),indent=2)
s=open('out/report.md').read()
s=s.replace('# Notes, map 9/15\n','''# Notes, map 9/15

## Run of 2026-12-27, round 0
For the regeneration ticket. No findings and no remarks.
- Holes and pits: the hall's dark floor at -64 is now a pit (W-12), in three closed parts with `data-pit`. Its floor is taken out, and compose fills it. Shapes and places of the platforms are unchanged.
- No hole was seen in the floor of any room in the hall trim, so no `data-hole` is set.
- Exits: the ways past the west and east corridors now run to x 896 and x 1154, about as far as the game map draws them.
- Walls and floors: all ground is laid stone, so the straight walls and the laid floor stay. The styles inside the file are those of today.
- Rooms: none. The brief lists none, and the chambers are floor with walls (R-02).
- Labels are the decorator's. The handoff asks for "Elevator" at both lifts, and says where stairs are.
- Tone: other heights were tried and -78 / -48 / 42 kept. The stair corridor then gets darker as it goes down.
- Tried and undone: a fade at the open end of the stair corridor. F-04 shows floor that ends plainly with the data.

Unsure:
- The walk along the hall's south wall belongs to map 9/14's data. It stays because F001 settled it; F-04 and Z-02 speak for a short way only.
- The side walls of the stair corridor end square at (704, 960) in the preview. W-10 wants them tapered, which is compose's work.
- The climbing west and east corridors get no lighter tone from compose.
''',1)
s=s.replace('- The hall\'s platforms, bridges and lifts have edges, with the pit floor at -64 under them. The tone is set to -78 / -48 / 42, so that the pit is darker.','- The hall\'s platforms, bridges and lifts have edges, with a pit at -64 between them.')
open('out/report.md','w').write(s)
