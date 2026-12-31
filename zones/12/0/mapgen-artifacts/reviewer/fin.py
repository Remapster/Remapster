import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map follows the data and the game map closely, and the sides of the ways past all exits are solid now, as the ticket asks. The dead end in F-11 is closed at its end, but the barricade that stops people farther up the same tunnel has no line. Two small faults are left in the decks of G-8 and G-9."
d['remarks']={"cartographer:tunnel-end-f11":"followed"}
d['coverage']['F-11']="end closed at x 800, as tunnel-end-f11 asks; the barricade across the tunnel at y 1404 has no line: raised"
d['coverage']['G-11']="bend into the walkway right; east side of the barricaded tunnel belongs to the F-11 finding"
d['coverage']['G-9']="ledge-4 full, its arrow on floor on both sides; the wall between two decks stops 9 px short at (944,1132): raised"
d['new']=[
dict(role="cartographer",cell="F-11/d3",box=[824,1398,839,1446],ids=["wall-7","wall-8"],severity="medium",category="missing",
 title="No line at the barricade that shuts the tunnel south of the south hall",
 text="Crates and planks lie across the tunnel at about y 1400 to 1409. The walkable floor and the reached floor both end there, at (826,1400) to (837,1405), and the data has no door or exit. E-01: a heap that fills a way from side to side is a wall line. The map draws the way open past it, for another 40 px. Right: one natural wall line across the tunnel at the near side of the barricade, about (825,1401) to (838,1405), ending on wall-7 and wall-8. Keep the tunnel behind it and its closed end at x 800, which tunnel-end-f11 asks for, but as a part nobody can reach (F-03): split wall-7 and wall-8 at the new line and put data-unreached on the pieces behind it only. This answers the question in the handoff dead-end-south. Also in: G-11."),
dict(role="cartographer",cell="G-9/d2",box=[942,1128,955,1134],ids=["wall-82"],severity="low",category="correctness",
 title="The wall between two decks stops 9 px short",
 text="wall-82 turns north at (944,1132), so the map shows one open floor from there to the east. The height map has a gap between the upper deck (-16) and the lower one (-18) as far as x 953, about 6 yalms long and 2 wide; the 3D view shows bare rock in it, and the game map runs its line on to about x 952. The upper deck is reached only east of x 953. Right: the line runs on from (944,1132) to (953,1132) as a built wall; the way past it, x 953 to 966, stays open."),
dict(role="decorator",cell="G-8/b3",box=[878,1029,893,1056],ids=["one-way-deck-ledge"],severity="low",category="readability",
 title="The head of a one-way arrow lies on a wall corner",
 text="The tip of one-way-deck-ledge lies at about (889,1032), on the corner of the wall north of the ledge, so the arrow seems to point into the wall. E-09: the head lies on the lower level with room around it. That level is only about 10 px deep straight north of the ledge; the way on lies to the north-east, x 891 to 901. Right: the head on free floor, for instance turned to the north-east and a little smaller (L-06 allows down to 0.3), still crossing ledge-3 at about (884,1046) with its tail on the deck."),
]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, Newton Movalpolos (12/0)

The ticket's reason is met: past all eight exits the sides of the way are solid and none is dashed (E-02). The remark tunnel-end-f11 is followed. One medium finding sends the map back: the barricade in the same tunnel, F-11, has no line. Two low ones are in the decks, G-8 and G-9.

## Routes

- Exit z0c0 to exit z0c2, by D-6, E-7, E-8: open, both ends at their signs. The two necks of the small platform in E-7 are ramps, 4 yalms over about 6; the data calls the platform out of reach, but the height map and the game map show the way.
- Exit z0c0 to the ring halls and the pit in I-7, by F-6, G-6, H-6, I-6: open.
- Exit z0ce to the pit in I-7, by K-6, J-6, J-7: arrivals only, then a drop at ledge-1. Both red arrows are clear.
- North hall to the decks, by F-7, G-7, G-8: open; the side way in F-8 and G-8 ends closed, as on the game map.
- Exit z0c4 to exit z0cc, by F-9, G-9, H-9, I-9, J-8, K-9, L-9, M-9: open. The small platform in K-9 has ramps like that in E-7.
- Decks to the north, over ledge-3 in G-8: one way; raised that the arrow's head lies on a wall.
- Decks to the south, over ledge-4 in G-9: one way, clear; raised the wall that stops short beside it.
- East hall to the north over ledge-7, I-7, and to the south over ledge-2, I-9: one way, both clear.
- Exit z0c6 to the south walkway and round to I-9, by E-9, F-10, G-10, H-10, I-11, I-10: open.
- Exits z0c8 and z0ca to the south hall, by D-10, D-11, E-11, F-10: open.
- South hall to the dead end, F-11: closed at its end; raised the barricade.

## Unsure of

- **Barricade in F-11.** I judged by E-01 and F-03: a line at the barricade, the tunnel behind it paler. An editor may prefer to leave the part behind out.
- **Signs at z0c2 and z0c6.** They are turned about 25 degrees from the last piece of their way, and one arm covers the end of a side line. They read well, so I raised nothing.
- **pillar-2 and pillar-8** are only on the game map; the data has no rock there. They stay.

Looked at and fine: the doors listed as "no line" are the gates of the three round halls and their machines. The four loose ends are cavern outlines that end open on the game map too. The exits that reach lists as cut off are parted by one-way drops, as the handoffs say. The drops listed without a line are the sides of short ramps.
""")
