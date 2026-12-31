import json,re
# rim of the hall, clockwise from the NW corner pillar; half columns 52 px wide, 26 deep
A=[(-26,0),(-22,13),(-13,22),(0,26),(13,22),(22,13),(26,0)]
lo,hi=563,1485
N=lambda c:[(c+a,lo+b) for a,b in A]
E=lambda c:[(hi-b,c+a) for a,b in A]
S=lambda c:[(c-a,hi-b) for a,b in A]
W=lambda c:[(lo+b,c-a) for a,b in A]
p=[(589,589),(589,563)]+N(794)+[(973,563),(973,518),(1075,518),(1075,563)]+N(1254)
p+=[(1459,563),(1459,589),(1485,589)]+E(794)+[(1485,973),(1530,973),(1530,1075),(1485,1075)]+E(1254)
p+=[(1485,1459),(1459,1459),(1459,1485)]+S(1254)+S(1024)+S(794)
p+=[(589,1485),(589,1459),(563,1459)]+W(1254)+[(563,1075),(518,1075),(518,973),(563,973)]+W(794)+[(563,589)]
d="M"+" L".join(f"{x},{y}" for x,y in p)+" Z"
R="M973,1485 L973,1530 L1075,1530 L1075,1485"
g=f'''<g id="hall" data-name="Hall">
<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="{d}"/>
<path id="wall-tce349" class="rm-s-wall_built" data-layer="walls" d="{d}"/>
</g>
<g id="south-recess" data-name="South recess">
<path id="floor-2" class="rm-f-floor_built" data-layer="floor-L0" d="{R} Z"/>
<path id="wall-t7a26d" class="rm-s-wall_built" data-layer="walls" data-unreached="1" d="{R}"/>
<path id="wall-1" class="rm-s-wall_built" data-layer="walls" d="M998,1485 L1050,1485"/>
</g>
'''
s=open('out/drawing.svg').read()
s=re.sub(r'(</defs>\n).*(</svg>)',lambda m:m[1]+g+m[2],s,flags=re.S)
open('out/drawing.svg','w').write(s)
H=[
("closed-rim",["decorator","reviewer"],"The hall is a single arena and the data has no exit, so the rim is closed all round (T-06). The north, west and east recesses end at a wall line on their closed double doors: no exit label, arrow or way past them.",[499,499,1549,1549],True),
("south-recess",["decorator","reviewer"],"Sealed behind the solid south wall: from the hall there is only a plain wall and a half column. Drawn as a part nobody can reach, with paler lines (F-03), and the south wall runs on across it, also behind the column. If the reviewer prefers T-06, delete the group south-recess whole; the hall stays closed without it.",[960,1459,1088,1552],True),
("simple-rim",["decorator","reviewer"],"Left out on purpose (W-07): the panels half a yalm deep beside the north, west and east doors and the pilasters next to them. Kept, though W-07 would let them go: the nine half columns and four corner pillars, each 1 yalm deep, as they stand solid in the hall and are the only shapes in it.",[550,550,1498,1498],False),
("floor-rings",["decorator"],"The rings, bands and tiles in the floor are a flat pattern (at most 0.05 yalm): no steps, holes or ledges. There are no stairs.",[563,563,1485,1485],False)]
json.dump([dict(id=i,**{"for":f},text=t,applies_to={"box":b},**({"meant":True} if m else {})) for i,f,t,b,m in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Nyzul Isle, map 77/0: cartographer, round r0

There was no feedback, no finding and no game map. The drawing follows the texture map, the height map and the 3D view.

- **Hall**: one laid floor on level 0 with straight built walls. The rim is closed, as the data has no exit; the wall runs across at the closed doors in the north, west and east.
- **South recess**: the 3D view shows a plain wall with a half column in front of it, so nobody gets in. It is drawn with paler lines (F-03) behind the closed south wall.
- **Left out on purpose**: the shallow panels and pilasters beside the doors (W-07), the door sills, the cornice and the door frames above the floor.
- **Kept**: nine half columns and four corner pillars.

## Unsure

- Whether the south recess should stay (F-03) or go (T-06).
- Whether the half columns should stay: at 1 yalm deep, W-07 lets them go.
- The data has no exit here. If the game does let people through one of the three doors, that side has to be opened.
''')
