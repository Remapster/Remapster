import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is right and reads well. Both boulders are rock again in the pictures and in the drawing, the ways past them are open, and the ledges on the ship meet the flight. No open finding is left."
d['changes']=[
{"id":"F001","status":"fixed","why":"Both boulders are back in the height and texture maps, and the walkable floor stops at their foot; the ways to the stacks are still floor."},
{"id":"F002","status":"fixed","why":"wall-13 and wall-29 follow the foot of the boulders in the new height map and agree with the bulges on the game map; both ways to the stacks are open."},
{"id":"F003","status":"fixed","why":"ledge-101 reaches the north side of the flight, ledge-102 closes the south side up to wall-55, and the flight is open between them. Leaving out the narrow strip outside the rails is fine at this scale."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Report, review r1 of map 55/5

All three findings are fixed and there is no new one. Only H-7, I-7, I-8, J-8 and H-9 changed in the drawing; I looked at all 18 cells again.

What I am unsure of:

- **Doors _jj1 and _jj2**, the heaps of planks. Nothing says when they are open. The ways, about 8 px wide, are drawn open.
- **The arrow at the upper cave** (G-9/b1). The 3D view shows an open edge without a barrier; nobody tried the drop in the game.
- **The four bridges off the map** are not on the game map. The 3D view of the whole zone, seen in r0, shows all four.

Doors: the tool still lists all five as "wall through". At _1jc, _1jd and _1j4 it is the covered shore line or the bridge's own side; at _jj1 and _jj2 it is the outline of the boulder and of the stack on each side of the way. None closes a way.

Drops: 83 are still listed beside walked floor without a line. The tallest, 16 yalms, is the ship's bowsprit and no floor. I did not check every one of the others.
""")
