import re,json
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
D=lambda pts,z=False:'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
B='rm-s-wall_built'
def w(i,s,z=False): return f'<path id="{i}" class="{B}" data-layer="walls" d="{D(P(s),z)}"/>'
floor=P("724,951 875,951 875,927 941,927 941,960 1021,960 1021,975 1037,975 1037,1055 1069,1055 1069,1121 1045,1121 1045,1183 1069,1183 1069,1208 1196,1208 1196,1224 1069,1224 1069,1249 1003,1249 1003,1183 1027,1183 1027,1103 1051,1103 1051,1073 1021,1073 1021,1089 923,1089 923,1073 893,1073 893,1103 917,1103 917,1152 899,1152 899,1121 875,1121 875,1055 907,1055 907,975 923,975 923,945 893,945 893,969 724,969")
beds={'wall-t19d08':"925,1015 963,1015 963,977 941,977 941,993 925,993",
'wall-td0f0f':"1019,993 1019,1015 981,1015 981,977 1003,977 1003,993",
'wall-tc4851':"925,1033 963,1033 963,1071 941,1071 941,1055 925,1055",
'wall-t6b932':"1019,1033 981,1033 981,1071 1003,1071 1003,1055 1019,1055"}
area=lambda p:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
d=D(floor,True)
for s in beds.values():
    p=P(s)
    if area(p)*area(floor)>0: p=p[::-1]
    d+=' '+D(p,True)
L=lambda i:i.replace('wall-','ledge-')
g={
'west-channel':('West channel',[
 w('wall-t6cbca',"852,944 836,944 836,928 724,928 724,992 836,992 836,976 852,976")]),
'garden':('Garden',[
 f'<path id="auto" class="rm-f-floor_built" data-layer="floor-L0" d="{d}"/>',
 w('wall-tfcdc8',"852,944 852,904 1092,904 1092,1144 1052,1144 1052,1160"),
 w('wall-tfce7d',"852,976 852,1144 892,1144 892,1152 924,1152 924,1144 1020,1144 1020,1160"),
 w(L('wall-t72ce7'),"724,951 875,951 875,927 941,927 941,960 1021,960 1021,975 1037,975 1037,1055 1069,1055 1069,1121 1045,1121 1045,1183"),
 w(L('wall-t53040'),"724,969 893,969 893,945 923,945 923,975 907,975 907,1055 875,1055 875,1121 899,1121 899,1152"),
 w(L('wall-t0e6bf'),"917,1152 917,1103 893,1103 893,1073 923,1073 923,1089 1021,1089 1021,1073 1051,1073 1051,1103 1027,1103 1027,1183"),
 ]+[w(L(i),s,True) for i,s in beds.items()]),
'stone-platform':('Stone platform',[
 w('wall-t3e730',"1052,1160 1092,1160 1092,1208"),
 w('wall-t54fd4',"1020,1160 980,1160 980,1272 1092,1272 1092,1224"),
 w('auto',"1045,1183 1069,1183 1069,1208 1092,1208"),
 w('auto',"1027,1183 1003,1183 1003,1249 1069,1249 1069,1224 1092,1224")]),
'east-tunnel':('East tunnel',[
 w('wall-t3e148',"1092,1208 1196,1208"),w('wall-t6d6fd',"1092,1224 1196,1224"),
 '<path id="auto" class="rm-f-floor_built" data-layer="context" data-covered="no" d="M1196,1208 L1228,1208 L1228,1224 L1196,1224 Z"/>'])}
s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n'
n=0
for k,(t,l) in g.items():
    b=[]
    for e in l:
        if 'id="auto"' in e: n+=1; e=e.replace('id="auto"',f'id="{"floor" if "rm-f" in e else "ledge"}-{n}"')
        b.append(e)
    s+=f'<g id="{k}" data-name="{t}">\n'+'\n'.join(b)+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n')
def h(i,f,t,box,**k): return dict(id=i,**({'for':f} if f else {}),text=t,applies_to={'box':box},**k)
DR=["decorator","reviewer"]
json.dump([
h('no-exit',None,'The whole walkable floor hangs together, but the data lists no exit or passage from it: this is a [U] zone, and people are brought in. That reach finds no exit is no mistake.',[724,927,1196,1249],meant=True),
h('low-ground',DR,"The ground round the walkways lies at -5 yalm, 6 to 11 yalm below them, and nobody can walk there. The game map draws it green, so the outer lines of the three chambers are drawn with no floor inside. The data has no water surface here; what fills the low ground is the decorator's choice.",[724,904,1092,1272]),
h('planting-beds',DR,"The four L shapes are open planting beds: holes in the floor with vegetables on poles over the low ground. They have no pit mark on purpose, because the game map fills them green and a brown pit would hide that. They need the farm green.",[925,977,1019,1071]),
h('west-end',None,"The west walkway is closed with a line on purpose. The deck ends at an open gap, and the deck beyond it is on another map of the zone. The data lists no exit or passage, and the game map draws a line there too.",[716,944,734,976]),
h('south-gate',None,"The south-west walkway ends at a closed water gate with a raised bridge flap. The wall across it is meant.",[888,1140,928,1156]),
h('east-stairs',DR,"Stairs climb east here from 5.8 to 12.6 yalm, x 1196 to 1228, treads running north to south. The walkable data stops at their foot and lists no exit, but the game map draws them. Their floor is in context, so it fades at the end; the game map closes it with a line. Please draw the flight, without an exit label.",[1196,1208,1228,1224]),
h('left-out',["reviewer"],"Left out on purpose, as on the game map: the four stone pillars at (908, 960), (1036, 960), (908, 1088) and (1036, 1088), and the small buttresses along the walls of the west channel and round the platform. All stand in the low ground.",[724,904,1092,1272]),
h('game-map-offset',DR,"The game map lies about 32 px east and 2 px north of the data. The drawing follows the data.",[700,890,1250,1290]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report: 259/15, r0

No remarks or findings were open.

## Drawn
- One floor on level 0: the west walkway, the garden, the three winding walkways, the stone platform and the east tunnel. The four planting beds are holes in it.
- The outer walls of the three chambers round the low ground, as on the game map, with straight built lines.
- The foot of the east stairs onward as a short way in `context`.

## Moved or left out on purpose
- Wall lines straightened by 1 to 3 px, and the gate grooves (4 px) taken out.
- The four stone pillars, the wall buttresses, the timber frames and the crops are left out; the game map draws none of the first three.
- The west end is closed: the deck ends at an open gap, with the next map's deck beyond it.

## Unsure
- East stairs: the data has no exit and no walkable floor on them. I left the end open and fading; the game map closes it with a line.
- Planting beds: by W-12 they could be pits. I set no mark, because the game map shows them green.
- Pillars: they are 5 yalm wide, so somebody may want them drawn.
""")
