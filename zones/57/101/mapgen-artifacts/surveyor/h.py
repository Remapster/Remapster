import json
def n(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
C=["cartographer"];R=["cartographer","reviewer"]
json.dump([
n("no-natural-lines",R,"The wall lines hold built lines only (all 70 are rm-s-wall_built), also with tracers=both, and no natural setting tried changed one line. So the shores, the rim of the central floor, the round islands and the rock columns have no line. Draw them from the texture and height maps: the pale band in the texture is the foot of each bank. This is a cave: its rock is natural, whatever class the traced lines carry.",[110,100,400,412]),
n("rock-columns",R,"Three rock columns run from the bed of the pool to the roof, at about (250,167), (179,206) and (323,242) in map units. Cut open they look like rings with water inside: that is the water sheet running through the rock. Each is a closed outline with bare paper inside, no water.",[176,158,333,254]),
n("storage-racks",["cartographer","decorator","reviewer"],"Two wooden racks of four decks, at about (281,132) and (369,219). The lowest deck, at 6.5 yalms, is floor people walk on and shows. The upper decks at 9.5, 11 and 14 yalms, with the chests and crates on them, are removed: 3D views show no ladder or ramp, and the data reaches none of them. The cover lists them as crossing from ground to ground; they are shelves, not bridges.",[265,119,383,235]),
n("west-shore",R,"The rock ledges round the west pool, 4 to 9 yalms up, and the low round islands show, but the data reaches none of them. They are parts nobody can reach, or raised ground, as the reviewer decides (F-03, F-05). The trim cuts at a fixed 10 yalms west of x 260 and 3 yalms over the floor east of it: a small jog of the rock at x 260 is that seam, no wall.",[110,115,262,304]),
n("step-k8",R,"Between the east cave and the south-east ledge the ground is joined at about (345,243), but by a rise of about 1.6 yalms (2.9 to 4.5). So people cannot walk up there; from the south they may drop down. The brief calls the south-east ledge out of reach, though its floor runs on west to the south hall over rock slabs at about (307,268). I could not settle from the pictures whether players get there.",[300,235,363,288]),
n("broken-landing",R,"The landing at (325,217) ends short of the central floor: there is a gap of 1 to 2 yalms with a fallen plank on the far bank. Draw it as it stands, not as a bridge.",[314,210,331,222]),
n("gate-south",C,"The dark bar across the south tunnel at (288,318) is a wooden gate with two leaves (door _1l1), seen from above. The way is open there.",[280,312,296,324]),
n("high-ledges",["reviewer"],"Small rock ledges 10 to 15 yalms up in the cave walls stay cut away; the largest is 41 square map units. Nobody reaches them and they would lie over the wall line.",[150,140,376,292]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Talacca Cove, 57/101: surveyor, round r0

One trim, `cave`. The walkable floor lies on one level, so one picture shows it all. Cover: passed, 100.0 % visible.

## What is removed
- East of x 260 (map units): everything more than 3 yalms over the floor. That is the cave's roof.
- West of x 260: everything above 10 yalms. The rock ledges round the west pool lie 4 to 9 yalms up, and the first cut took them away.
- The upper decks of the two storage racks, and six crates on them. They hid the lowest deck, which people walk on.

## Not shown, on purpose
- The upper decks of the racks: no ladder or ramp leads up.
- Small ledges 10 to 15 yalms up in the rock.

## Remarks and findings
None in this round. There is no game map for this map, so shapes were judged by the 3D views and the height data only.

## Unsure
- The wall lines have no natural lines: shores, rims and rock columns are missing. Seven natural settings, alone or together, did not change a line, nor did a trim without the boxes bring any. This may be a fault in the tracing. No setting is saved.
- Whether players reach the south-east ledge (K-8). A step of about 1.6 yalms parts it from the east cave; to the west its floor runs on to the south hall over rock slabs.
- Whether the ledges and islands of the west pool are to be drawn as parts nobody can reach or as bare rock.
''')
