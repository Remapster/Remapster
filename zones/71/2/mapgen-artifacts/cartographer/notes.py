import json
D=["decorator"];R=["reviewer"];B=D+R
def e(i,f,t,box,**k): return dict(id=i,**{"for":f},text=t,applies_to={"box":box},**k)
ALL=[720,765,1285,1282]
h=[
e("two-levels",B,"Two levels, as on the game map: floor-L1 is the gallery at 6 yalm round each square and the four bridges, floor-L0 the pits at -2, the stands at 0, the passages and the entrance corridor. The gallery's edges are solid; the ways under it are dashed. The brief lists only level 0, because no path in the data reaches the gallery.",ALL),
e("islands-meant",B,"reach lists every pit, stand, passage and the entrance corridor as an island. Meant: the gallery's edges cross the ways below them as seen from above, and a fence stands between pits and stands. The entrance corridor joins the stands of the north-west square under the gallery, along the dashed lines.",ALL,meant=True),
e("closed-stands",R,"In each square the two stands beside the machines (north and south of them) have no way in: fence, machines and house wall close them; the doors seen in the wall lead to no floor in the data. Drawn as plain floor, as on the game map.",[915,819,1146,1229]),
e("entrance",B,"The corridor's north end is a large closed double door at y 844. The game map puts the arrow and the name Aht Urhgan Whitegate there, so it is drawn open with a short way past it in context, though the brief lists no exit and the game map closes the end with a line. The exit label belongs here.",[725,808,747,844]),
e("gate-passages",B,"The eight passages behind the gates are drawn as covered ways: paper with dashed sides. The game map leaves them out. Each ends blind in the data, so its far end has a dashed line, and the pairs near y 1024 do not join. The brief offers a room outline for them; the covered way was chosen because they are dark, roofed and not on the game map.",[892,770,1169,1278]),
e("alcoves-left-out",R,"The north-east, south-west and south-east squares have a shallow alcove under the gallery where the north-west one has its entrance (traced as wall-td520b, wall-t06f9c, wall-t9fcb3). Left out: it is blind, hidden under the gallery and not on the game map.",[788,886,1273,1162]),
e("stairs",D,"Two flights in each square, from the stands (0) to the gallery (6). North-west square: x 800 to 817, y 862 (foot) up to y 826 (top), and y 930 up to y 966. The others are mirrored: x 1244 to 1261 in the east, y plus 256 in the south. Both ends are open; the game map marks them with a thin line.",[800,826,819,966]),
e("ramps",D,"The gate ways slope from 0 down to -2 without steps, north-west pit: y 833 to 852 and y 940 to 959. The game map has a thin line across each. Plain floor in the drawing.",[890,819,915,973]),
e("wooden-stand",D,"A tiered wooden stand, highest (1.9 yalm) at the pit. Its two sides are drawn as ledges; the low outer side (x 846 in the west, x 1215 in the east) is climbed over and has no wall. The game map draws a thin line there.",[846,877,870,915]),
e("machines",D,"The walled bay beside each pit holds two caged machines, 4 to 6 yalm high. The drawing has its walls and plain floor. The game map draws a thin line through the middle (y 896 in the north, y 1152 in the south); without the machines or that line the bay looks like an empty hall.",[934,875,979,917]),
e("stalls",D,"Two stalls with cloth canopies in each square, small brown boxes on the game map: north-west square about x 840 to 862, y 826 to 836 and y 956 to 966. The stone blocks behind them (x 837 to 866, 2 yalm deep) are left out of the wall.",[837,816,866,836]),
e("game-map-offset",B,"The game map draws the squares slightly larger and up to about 10 px off to the south. Positions here are those of the geometry.",ALL),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Cartographer's report, map 71/2, round r0

There were no remarks and no findings.

## Drawn
- Four squares of one shape, mirrored: pit with two gate ways, stands, bay of the machines, wooden stand, stairs, gallery round it.
- Gallery and four bridges on the upper level; the ways under the gallery are dashed.
- The entrance corridor, open to the north, with a short way past it.
- Eight passages behind the gates, as covered ways. The game map does not show them.

## Moved or left out on purpose
- Door frames, the stone blocks behind the stalls, pillar feet and the machines' cages have no wall lines.
- Three blind alcoves under the gallery are left out.
- The bridges are drawn at one width; their slightly narrower ends are left out.

## Checks
- `svgq finish` reports loose ends: the feet and tops of the stairs' walls and the low ends of the wooden stands. They end in the open on purpose.
- It reports islands: see `islands-meant` in the handoff.
- It reports no line at the doors _jz7 and _jz8. All eight gates stand in dashed ways under the gallery, drawn at the passage's width (21 px); the doors are 14 px wide.

## Unsure
- Whether the gate passages should be covered ways, rooms, or left out as on the game map.
- Whether the entrance should count as an exit: the brief lists none, the game map names Aht Urhgan Whitegate.
- Whether players can enter the stands and gallery. The data's paths do not reach them; they are drawn at full strength, following the surveyor's reading.
- Heights hardly show: 8 yalm between pit and gallery is too little for the usual tones. The heights are left as mapgen sets them.
''')
