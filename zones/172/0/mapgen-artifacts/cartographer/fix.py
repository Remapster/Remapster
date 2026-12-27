s=open('scratch/build.py').read()
s=s.replace("floor('west-tunnel',[tn+ts[::-1]],F)","""def soft(p):
    o=[p[0]]
    for a,b in zip(p,p[1:]):
        o+=[(round(a[0]*.75+b[0]*.25),round(a[1]*.75+b[1]*.25)),(round(a[0]*.25+b[0]*.75),round(a[1]*.25+b[1]*.75))]
    o=[o[0]]+o[2:-2]+[p[-1]]
    return [q for i,q in enumerate(o) if i==0 or q!=o[i-1]]
ws1,ws2,es1,es2,es3=map(soft,(ws1,ws2,es1,es2,es3))
floor('west-tunnel',[tn+ts[::-1]],F)""",1)
s=s.replace("(1254,1294),(1052,1452)","(1254,1294),(1005,1452)").replace("((1052,1452),(1050,1334)","((1005,1452),(1050,1334)")
s=s.replace("(1050,1334),(1048,1136)","(1050,1334),(1050,1194)").replace("((1048,1136),(1050,897)","((1050,1194),(1050,897)")
s=s.replace("1189,883","1184,883").replace("1189,896","1184,896")
open('scratch/build.py','w').write(s)
import json
B=lambda *b:{"box":list(b)}
D=["decorator","reviewer"]
h=[
("southwest-pool-water",D,"The game map fills the hollow at the west end of the southwest tunnel green, as water, and the ground falls away there to -13. The cartographer cut it out of the floor, so it shows bare paper until the decorator draws the pool up to the walls. Its edge towards the tunnel, x 1005 to 1010, has no wall line: that edge is the decorator's.",B(985,1428,1010,1452),{}),
("canal-water",D,"The canal between the two thin shore lines has no floor and waits for its water, which runs on under the bridge (971 to 1013, 859 to 869) and round the brick water work. The canal is open at y 512 and y 1152 on purpose: the data ends there and the game map fades the water out.",B(967,512,1018,1152),{}),
("canal-shore-moved",["reviewer"],"At the narrowest spots the shore lines are moved up to 2 px into the water, so that the bank stays visible between its two lines. People can wade there.",B(960,512,1024,1152),{}),
("water-work-wheels",D,"The brick water work is drawn with its two arms, as on the game map. The two wheels in the slots (979 to 985 and 995 to 1001, 781 to 793) and the two beams north of them are no floor in the drawing. The walkable data counts the tops of the wheels as floor. A landmark may show them.",B(976,779,1010,797),{}),
("water-work-upper-strip",["reviewer"],"The south strip of the water work stands 2 yalm above its deck, so a ledge at y 806 closes it off. The data counts its north part as walkable, but no step leads up to it in the height map. The game map draws no line there.",B(978,806,1008,817),{"meant":True}),
("small-loop-open",["reviewer"],"The west way of the small loop is drawn open, as on the game map. Rocks up to 2 yalm high lie across it at y 1334 to 1340, and the walkable data has a gap there: whether people can pass is not certain.",B(1048,1328,1064,1344),{}),
("rock-pillar-drawn",D,"The small closed outline in the great chamber is a rock pillar from floor to ceiling, no pit. The game map does not draw it; it is larger than 9 square yalms.",B(1128,1098,1139,1108),{}),
("chamber-clutter-left-out",D,"Sheds, crates, the rubble heap and the low rock steps in the great chamber are left out, as on the game map. The traced lines there are not used. The same goes for the shelves in the four cells and the block in the hall at (1059, 792).",B(1047,1048,1194,1193),{}),
]
json.dump([dict(id=i,**{"for":f},text=t,applies_to=a,**x) for i,f,t,a,x in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Zeruhn Mines, 172/0, round r0

There were no remarks and no findings.

## Drawn
- The west tunnel, the canal with its banks, the bridge, the water work, the brick halls with their four cells, and the mine tunnels.
- Brick and planks have straight walls and the laid floor colour. Rock has uneven walls and the natural colour.
- Both exits are open. The way to Bastok Mines goes on as far as the game map draws it. The way to Korroloka Tunnel goes on for a short piece, as the game map draws none.
- The four cells are floor with walls, not rooms: the data has no door at them.

## Moved or left out on purpose
- The wall of the great chamber follows the outer rock. The traced line jumps inward on the west side.
- The shore lines are moved up to 2 px into the water at the narrowest spots, so that the bank stays visible.
- The dark strip west of the southwest pool, the sheds, crates, rubble, shelves and low rock steps are left out.
- The wheels and beams of the water work are left to the decorator.
- The rock pillar in the great chamber is drawn, though the game map leaves it out.

## Unsure
- Small loop, (1056, 1336): it is drawn open, but rocks lie across it and the data has a gap in the walkable floor.
- Southwest pool, (997, 1440): it is treated as water, as on the game map. The brief also lists part of it as floor nobody walks.
- Water work, south strip (978 to 1008, 806 to 817): it is closed off by a ledge 2 yalm high, though the data counts part of it as walkable.
""")
