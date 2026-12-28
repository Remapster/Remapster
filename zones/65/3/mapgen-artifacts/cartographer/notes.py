import json
D,R=['decorator','reviewer'],['reviewer']
b=lambda *x:{'box':list(x)}
H=[]
def h(i,f,t,x,meant=False):
    e={'id':i,'for':f,'text':t,'applies_to':b(*x)}
    if meant: e['meant']=True
    H.append(e)
h('bank-below-passage',D,'The line across the chamber is a steep bank, about 3 yalm high, from wall to wall. The floor from the passage at (1344,1090) lies above it, the chamber below: people can drop down, and by the slope of the ground not climb back. Measured from the heights, not tried in the game. It is a place for a one-way arrow (E-09), pointing south-west.',(1328,1108,1362,1136))
h('streams',D,'The dark strips in both courts are drawn as plain floor, with no line: their banks are gentle, the 3D view shows dark, leafy mud, and the game map shows plain ground. If they are to be water, the cartographer must first cut them out of the floor.',(768,928,1172,1110))
h('terrace-ramps',D,'Where the ledge of a terrace ends in the open, the ground is a ramp between terrace and court: one before the house at (896,900), one before (896,1016), one before (1064,992), one before (1152,1144). The gaps are meant.',(884,925,1165,1122))
h('houses',D,'The short built lines are the front walls of the four stilt houses, their double doors shut. The floor behind them is inside the house, which nobody enters. The game map shows only the bulge of the court wall. The other three are at (896,1006), (1072,992) and (1152,1134).',(880,902,912,922),True)
h('house-south',R,'Inside of a shut stilt house, see houses.',(880,998,912,1018),True)
h('house-east-court-west',R,'Inside of a shut stilt house, see houses.',(1062,976,1081,1008),True)
h('house-east-court-south',R,'Inside of a shut stilt house, see houses.',(1136,1127,1168,1146),True)
h('terrace-north-west',R,'The terrace along the north-west of the west court stands about 7 yalm over the court. I found no ramp or bridge up to it in the data.',(756,910,828,988),True)
h('terrace-east-strip',R,'This strip of terrace has no ramp; the way over to the corner is cut by lower ground 4 yalm wide.',(1214,1008,1231,1050),True)
h('corner-tiers',R,'In most corners of the courts a middle tier lies between ground and terrace, about 4 yalm over the ground and 3 under the terrace: hence the two lines close together. People get to these tiers only by dropping from above.',(764,922,1230,1124))
for i,x in enumerate([(764,922,790,953),(934,924,966,953),(936,962,964,998),(810,1030,837,1062),(1084,921,1112,954),(1126,923,1158,952),(1083,1098,1115,1124),(1190,1098,1223,1124),(1190,980,1231,1013),(1155,1048,1180,1083)],1):
    h(f'tier-{i}',R,'A middle tier, reached only by dropping from above, see corner-tiers.',x,True)
h('corner-north-east',R,'The top of this corner has no bridge or ramp to it in the data.',(1200,980,1233,1005),True)
h('trunk-bridges',D,'The short trunk bridges between terrace pieces, about 4 px wide, are not drawn as bridges: the ledge runs along their edge, and the small gap behind each is plain floor.',(756,916,1228,1128))
h('dais',D,'The open ring is the edge of a stone dais 2 yalm high, with its steps on the east side. The steps are the decorator\'s.',(626,982,650,1002))
h('passages-north-west',R,'The two ways past the passages lead to one chamber on map 65/1. Drawn true they would run into each other, so each leans aside a little past the edge of the map.',(690,775,740,834))
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Mamook 65/3, r0

There were no remarks and no findings to answer.

## Drawn
- One floor of natural ground, with the outer walls from the walkable floor of the data, smoothed a little.
- The ledges round the terraces of both courts, open at the four ramps, and the middle tiers in the corners.
- The plank bridges and the platform in the east court, as an upper level.
- What the game map leaves out: the west cave, its two side chambers, the chamber at (1024,1056) and the short dead end at (864,1056).
- The two doors at (736,992) and (1280,1088) as openings with short built jambs.
- The four passages to 65/1, open, with a short way past each.

## Moved or left out on purpose
- The ways past the two north-west passages lean aside. Drawn straight they run into each other.
- The step the surveyor saw across the tunnel at (1216,1160) has no line. In 3D the floor runs on; the step is where the roof was cut.
- The curved ledge at (1344,1120) is real: a steep bank about 3 yalm high, from wall to wall.
- The trunk bridges are part of the terrace edge. They are too narrow for two lines.
- Stream beds, tree trunks on the ground, jar cages, canopies and stalls have no line.
- The doors _1tj and _1tk are on the jar cages at (1112,960), so there is no wall to open.
- Low banks of 1 to 2 yalm in the side chambers are left out. Two longer ones in the tunnels have a short line.

## Unsure
- Whether the stream beds should be water. They are plain floor now.
- Whether people can climb the bank at (1344,1120). The slope says no; it was not tried in the game.
- Whether anybody gets onto the north-west terrace of the west court. I found no way up.
- The house fronts are drawn though the game map has only the bulge.
- The marker map_from_c at (683,773) lies outside the floor of this map, and map_to_a at (1363,1109) lies just outside the wall.
''')
