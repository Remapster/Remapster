import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both medium findings are put right: Platea Triumphus has the type place in two lines inside its square, and a wall line closes the shut gate at the avenue's north end. The end of the city wall and the porch of the Inventors' hall are right too. Only three low findings for compose stay open, and nothing new came up."
d['new']=[]
d['changes']=[
{"id":"F003","status":"open","why":"Both free ends of wall-32 and of wall-33 and the north end of wall-41 (1416,908) are still cut off square. I take back what I said of ledge-38 and ledge-39: their east ends flank the open foot of a flight of stairs, and an end at an opening stays wide (W-10). The west end of ledge-5 is wide again for the same reason. So only wall-32, wall-33 and wall-41 are left, for compose."},
{"id":"F005","status":"open","why":"Nothing changed: the shadow under wall-23 still shows only from about x 865 to 1000, and the patches along wall-7 (G-10/a2) and at the south corner of the Inventors' hall (J-10/b4) are as before. It waits for the editors."},
{"id":"F008","status":"open","why":"Nothing changed: the deck and its edges are gone at about x 1690, while floor-22 runs to x 1724. It waits for the editors."},
{"id":"F011","status":"fixed","why":"The name has the type place, in two lines inside the square. It crosses no wall, lies between two grid lines and keeps clear of the fountain; only the faint rings of steps run under it. It is no duplicate of F006, which is about two exit names on a grid line and not about a label's type."},
{"id":"F012","status":"fixed","why":"wall-19 now runs on from 1011,474 to 1029,474 and meets wall-18 in a plain corner, so the avenue ends at a wall line."},
{"id":"F013","status":"accepted","why":"The Inventors' hall is right: the gold stops at the shop's front and the outlined porch matches the light square of the game map. For the other three I accept the decorator's reason: the game map has no closed light square there, and R-06 keeps only a porch that it draws."},
{"id":"F014","status":"fixed","why":"The end is a straight line in the strength of wall-71 and wall-72, and both corners are plain, with no knot."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
i=s.index('## Routes'); j=s.index('## Unsure'); k=s.index('## Tool reports')
r=s[i:j].replace("Ends at an opening that is none: raised.","Ends at a wall line where the gate is shut; walked again in r1.").replace("E-8, F-8, G-8. Clear all the way.","E-8, F-8, G-8. Clear all the way; walked again in r1, the stairs by ledge-77 are open at both ends.")
head="""# Review r1 of map 256/0, Western Adoulin

47 cells looked at. Fixed: F011, F012, F014. Accepted: F013. Still open, all low and for compose: F003, F005, F008. Nothing new.

## The ticket

- **N-03: done.** Platea Triumphus has the type place, in two lines inside the square. Big Bridge has it too. Jorius Yett has region, the largest type that fits its street.
- **compose drawn anew:** the ends of ledges are right: they taper where stairs only run beside them and stay wide at an opening. Free ends of three walls are still square (F003). The map has no road and no natural ground inside its walls, and I saw no trace of a roof.
- F011 is no duplicate of F006: that one is about exit names on a grid line.

"""
uns="""## Unsure

- **Platea Triumphus:** the name lies over the faint rings of steps round the fountain. N-06 wants 3 px from every line, N-03 the largest type that crosses no wall. I put N-03 first, as the ticket asks for it.
- **The gate (H-4):** the game map leaves its gap open; the line follows E-01 in its text of 2026-12-29.
- **Halls (F013):** only the Inventors' hall has a porch now, as on the game map, though the texture shows a bay at all four.
- **Ledge ends (F003):** W-10 does not say in so many words what counts as an opening at a flight of stairs. I read the open foot of a flight as one.
- **Ceizak Battlegrounds (F006):** the grid line still passes between its two lines of text. Accepted before.
- **Simulated drops:** I looked at one of the many along street walls in 3D (r0); a wall stands there, so no arrow is due.

"""
t=s[k:].replace("25 spots","24 spots")
open('out/report.md','w').write(head+r+uns+t)
