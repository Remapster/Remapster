import json
H=[]
def a(i,f,t,b,m=False):
    e={"id":i,"for":f,"text":t,"applies_to":{"box":b}}
    if m:e["meant"]=True
    H.append(e)
R=["reviewer"];D=["decorator","reviewer"]
a("palisade-k7",D,"A palisade closes the way east (wall-58). The game data has no walkable floor past it, so that land stays drawn with lines at half opacity, though the game map shows it open.",[1334,785,1548,972],True)
a("palisade-j9",D,"A palisade closes the way to the pond land (wall-59). No path reaches the floor behind it: lines at half opacity.",[1216,1102,1360,1232],True)
a("palisade-e11",D,"The west exit of the original is gone: a palisade (wall-60) shuts it. The floor behind stays, fading out, because the game map draws it. It needs no exit label or arrow.",[530,1340,580,1394],True)
for i,b,t in [("gate-k6",[1390,700,1424,715],"Stone gate, door _2a1"),("gate-g6",[830,688,846,718],"Stone gate, door _2a0"),("gate-l5",[1490,561,1506,592],"Stone gate, door _2a2"),
 ("gate-h7",[1064,872,1092,912],"Wooden gate between two hills, door _2a3"),("gate-l9",[1418,1165,1462,1179],"Wooden gate, door _2a4"),("gate-g11",[882,1420,920,1436],"Wooden gate, door _2a5"),("gate-j12",[1224,1446,1238,1487],"Wooden gate, door _2a6")]:
    a(i,D,t+": two blocks with the door's opening between them. The inside of a block is not reached on purpose.",b,True)
a("tower-i8",D,"The guard house of the original is gone. A round wooden orc tower on a stone base stands there (wall-2), closed: a landmark could make it clear.",[1094,1031,1114,1051],True)
a("palisades-free",D,"Palisades that bar part of a way: wall-61 (J-8), wall-62 (I-6), wall-63 and wall-64 (I-9), wall-65 (I-7). Loose ends of wall-61, wall-62 and wall-63 are where people walk round.",[1090,726,1268,1230])
a("caves-ended",D,"The caves at E-6 and J-8 led to another zone in the original. Here people can still walk in, but they end: one closed dashed outline each, no exit.",[617,732,642,768])
a("cave-j8",D,"As caves-ended: a cave that ends, no exit.",[1316,994,1342,1030])
a("platforms",D,"About 20 orc watch platforms of 10 by 9 px with a ramp (upper-level pieces in the brief), short fences and barricades under 15 px (also those in G-6, G-9 and J-10) are left out: too small, and the game map shows none. Platforms could be small landmarks. The largest group is in F-7 to I-10.",[640,730,1260,1430])
a("places-as-they-were",R,"Places of the table that stay as they were: 6 and 8 only lost their crystal lines, so ledge-6, wall-22 and wall-23 are gone; 10 and 15 lost trees only. At place 4 the crystal line is gone and the rock spike now follows the traced line.",[1260,712,1556,1324])
a("ledge-4",R,"Unsure: ledge-4 comes from the approved original and I left it, but it walls the East Ronfaure exit off. The heights along x 930 rise evenly there with no step, and the data floor runs through. If you agree, ask for it to be opened.",[914,694,946,710])
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Jugner Forest [S], round r0

No remarks and no findings. The drawing is the original's; only the places that differ are changed.

## Changed
- Exits: new caves to Vunkerl Inlet at L-6, L-9 and I-12, the last with the new ground west of J-12. The caves at E-6 and J-8 now end. The west way at E-11 is shut by a palisade.
- Seven gates, each with an opening as wide as its door.
- Palisades. Those at K-7 and J-9 shut off whole areas, which stay drawn with lines at half opacity.
- I-8: the guard house is gone, a round orc tower stands there.
- L-7 and J-9: the lines of the original's crystals are gone. J-10: the rock spike follows the traced line.

## Left out on purpose
- The orc watch platforms and short fences: about 10 px each, and not on the game map.

## Unsure
- `ledge-4` (G-6), from the original, walls off the way to East Ronfaure, but the heights show no drop there. I left it.
- The game map shows no palisades or gates. The areas at K-7 and J-9 are drawn as out of reach because the game data has no way in.
- The far ends of the new caves, past the exits, are short straight pieces: the game map draws none.
""")
