s=open('scratch/draw.py').read()
a="def rnd(poly"
assert s.count(a)==1
s=s.replace(a,"""seams=[(776,739),(711,1244),(905,1374),(1207,1237),(1146,1369),(1398,1129),(1477,1128),(1080,1255),(1149,810),(637,811),(700,1364),(1287,810),(458,1377),(838,1120),(897,1000)]
D=unary_union([Point(p).buffer(11) for p in seams])
sm=F.buffer(-3.5).buffer(7).buffer(-3.5)
F=F.difference(D).union(sm.intersection(D)).buffer(.3,join_style=2).buffer(-.3,join_style=2)
def rnd(poly""")
open('scratch/draw.py','w').write(s)
import json
H=lambda i,f,t,**k:dict(id=i,**({'for':f} if f else {}),text=t,**k)
b=lambda *v:{'box':list(v)}
D=['decorator','reviewer']
json.dump([
 H('cavern-outlines',D,"The pale uneven lines (data-unreached) are the walls of the great caverns the walkways cross. They are taken from the game map, since the data has them only as short slivers of rock where a tunnel meets a cavern. Nobody walks there: no floor is drawn inside and no pit fill, as the game map has none. North of (778,664), (842,654), (998,660) and (1054,648) they end open, as on the game map.",applies_to=b(440,640,1620,1510)),
 H('machines',D,"The three round halls at (704,864), (768,1312) and (1280,1056) are plain floor. A small ring in the centre, radius about 7 px, is the foot of the machine: a landmark for the decorator. The gates on the diagonals open onto the shafts and have no line of their own.",applies_to=b(670,830,1312,1344)),
 H('pillars-to-add',D,"Rock pillars beside the walkways are not in the drawing. The game map shows small rings at about (584,860), (836,1048), (864,1092), (1132,1036), (1192,1012) and (1236,972); also at (836,840) and (1444,1024), where the data has none.",applies_to=b(556,800,1472,1132)),
 H('ring-pillars',D,"The closed uneven outlines at (832,736), (1152,928), (1024,736) and (1024,1376) stand round rock pillars, so they have no hole or pit mark. The two at (1150,867) and (1091,1376) are open shafts between planks with nothing walked below: pits.",applies_to=b(810,710,1175,1400)),
 H('one-way-mine-shaft',D,"The line at x 1248 is a drop of 4 yalms from the plank way (-16) to the platform (-20). People from exit z0ce can come down here and not go back up.",applies_to=b(1236,850,1260,878),meant=True),
 H('one-way-east-walk',D,"The line at y 1153 is a drop of 4 yalms, from -16 in the north to -20 in the south. It works one way, southwards. The game map draws the line too.",applies_to=b(1200,1142,1232,1164),meant=True),
 H('one-way-deck',D,"The line at x 912 is a drop of 4.5 yalms from the western deck (-13.6) to the eastern one (-18.1). It works one way, eastwards.",applies_to=b(900,1120,926,1148),meant=True),
 H('south-part-one-way',D,"The southern part with exits z0c6, z0c8 and z0ca is reached from the north only by the two drops at (1216,1153) and (912,1135); svgq reach reports these exits for that reason. The walkable floor agrees.",applies_to=b(380,1150,680,1410),meant=True),
 H('deck-ledge',D,"The line at y 1046 is a step of 3 yalms, from the deck in the south (-12.7) down to the row in the north (-16).",applies_to=b(870,1038,898,1054)),
 H('stairs-seen',['decorator'],"Stairs or ramps between the walkway and the lower platforms, 4 yalms each: (512,1387), (768,1237) and (1216,1106). Plank ramps with steps in the texture also lie at (970,1100) and (1160,1120)."),
 H('dead-end-south',D,"The tunnel south of the south hall ends open at (800,1438), where its floor ends in the data. No exit is there and nobody gets past about (834,1404).",applies_to=b(796,1396,842,1448)),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Newton Movalpolos, map 12/0, round r0

First drawing. There were no remarks and no findings.

## What was done

- **Floor and walls.** The rock tunnels follow the walkable floor, smoothed, as natural ground with uneven walls. The plank walkways, decks and halls are redrawn with straight lines as laid floor.
- **Traced lines.** None of the 153 is kept under its own id. Many ran along scaffolds and the plates at the bottom of the pit. The walls follow the walkable floor instead, so all of them have new ids, and `svgq diff --traced` lists every traced line as dropped.
- **Ledges.** Inside the floor there are lines at the drops at (1248,864), (1216,1153), (912,1135) and (883,1046), and between the walkway and its lower platforms at (512,1383), (768,1242) and (1216,1113). The stairs to those platforms are left open.
- **Way to Mine Shaft #2716.** The plank way to exit z0ce is drawn from the picture, as the surveyor asked.
- **Caverns.** Their outlines come from the game map, as pale lines.
- **Halls.** The gates of the round halls are street, as on the game map, so there are no rooms.

## Left out on purpose

- Scaffolds, the plates at the bottom of the pit, and the upper deck over (1556,1156), which the game map does not draw.
- The pillars beside the walkways and the feet of the machines: landmarks, handed to the decorator.

## Reports that stay

- `reach` names exits z0c6, z0c8, z0ca and z0ce. They lie behind drops that work one way, and the walkable floor is split there too.
- `doors` finds no line at 18 of 24 doors: the gates and machines of the halls, which are open floor.
- `lint` names four cavern lines that end open in the north, as on the game map.
- `drops` lists the edges of the machines, the hall gates, stairs, and the tunnels past the exits.

## Unsure

- Whether the cavern outlines should be this pale, and whether the caverns should be filled as pits. The game map does not fill them.
- That people can really drop down at (1248,864). It follows from the heights only.
- The tunnel end at (800,1438): it is left open, though no exit is known there.
""")
