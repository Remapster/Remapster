import json
c={
"S1":"cliff closed by wall-133 and wall-137 where the cave mouth was, nothing behind it",
"S2":"ledge-1 is back along the west and south edge of the slab, ends open; ledge-t16a86 stands at its hollow; no rest of the ruin. Loose ends are meant",
"S3":"ruin gone, open sand; ledge-t1098b stands at its hollow, its loose ends are meant",
"S4":"ruin gone, open sand up to the spurs of the rock; ledge-t36183 stands free, loose ends meant",
"S5":"ledge-2 is back on the slab's edge, ledge-t91b79 at its hollow; no trench or arrow left",
"S6":"bay closed by wall-137 and wall-139, no way behind; the maw's name is clear of the cliff",
"S7":"central ruin and court gone, floor runs on; ledge-t80ee6, ledge-t36183 and ledge-t6c6f1 are short lines people walk round",
"S8":"ledge-2 follows the slab; ledge-t6c6f1, ledge-t91b79 and ledge-te9f78 at their hollows; way south to J-9 open",
"S9":"bay closed by wall-136 and wall-138, nothing behind it",
"S10":"cliff closed by wall-138 and wall-139; wall-29 beside it is the original's far cliff",
"S11":"ledge-4 is back on the slab's edge, ledge-tbada6 at its hollow; ruin, signs and covered ways gone",
"S12":"ledge-3 is back on the slab's edge, ledge-t2e411 at its hollow; ways to H-10 and F-10 open",
"S13":"bay closed by wall-135 and wall-136, nothing behind it",
"S14":"ruin and its covered way gone, bay closed; the slab at (1270,1102) has no line, as in the original",
"S15":"ruin gone; covered way to the plateau open at both mouths, red arrow on the drop; ledge-t221bd at its hollow; the slab at (492,1416) has no line, as in the original",
"whole":"same desert as the original without ruins, exits and signs; both ponds, the rock, palms and three printed names are there; no other way, road or water in this zone's data or game map"}
d={"format":"remapster-review-delta/1",
"summary":"The four slab ledges of the remark slab-ledges are drawn, on the edges the heights show and with both ends open. Ruins and exits of the original are gone, every old cave mouth is closed and all ways are clear. No new findings.",
"remarks":{"cartographer:slab-ledges":"followed: ledge-1 to ledge-4 are open built lines at the points given, along the west and south edge of each slab in heights and texture; floor runs on under them, and no covered way, trench or arrow came back"},
"coverage":c,"new":[],
"changes":[{"id":"F001","status":"fixed","why":"Looked at all four at zoom 6 over heights, texture and original: ledge-1 (677,787), ledge-2 (1189,947), ledge-3 (869,1171) and ledge-4 (421,1331) lie on the slab's edge, where the ground rises from about -0.8 to 1.7 yalm within 4 px (at C-10 from 7.1 to 9.9)."}]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
r=open("out/report.md").read()
routes=r[r.index("## Routes"):r.index("## Unsure of")]
open("out/report.md","w").write("""# Review r0 of 218/0, Abyssea - Altepa

No new findings; F001 is fixed. All 15 spots and the whole map were compared with the original, and the map with the heights, the texture and the game map.

## Remark slab-ledges

Followed. ledge-1 (E-6), ledge-2 (I-7), ledge-3 (G-9) and ledge-4 (C-10) lie along the west and south edge of their slabs, where the heights step up by about 1 to 2.8 yalms. Both ends are open, the floor runs on under them, and no arrow, trench or covered way came back.

"""+routes+"""Walked again in this review on the whole map and at zoom 2: the four new ledges close no way.

## Unsure of

- **Two more slabs of the same kind have no line**: J-9 (1270,1102), with a step of about 2 yalms, and D-11 (492,1416), about 1 to 2 yalms. The remark names only four and the original has no line at these two, so I did not raise them. An editor may want them alike.
- **The short ledges in the open sand**, now fourteen, look like stray ticks at full size, and the game map shows none. They stand at real drops (W-05), so they stay.
""")
