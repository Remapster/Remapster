import json
w=[("F001","fixed","wall-1 and wall-2 cross at (1024, 960), as long as the crosses on 75/1, and the ways round them are open."),
("F002","fixed","All six platforms are there at the positions named, the same square and disc as on 75/1."),
("F003","fixed","All five platforms are there, the same square and disc as on 75/1, clear of the walls."),
("F004","fixed","All five are now the square with a disc of radius 6, with the classes of 75/1."),
("F005","fixed","The three discs have radius 6 and the paper fill, the same as on 75/1."),
("F006","fixed","Every doorway is one wall with an 8 px gap, as on the other maps. The chambers and halls kept their places, all ways are open, and the floor follows the walls."),
("F007","open","The sixteen plinths have the shape, size, class, drawing layer and distance from the middle of those on 75/1. Only the columns differ: radius 5 here, 3 on 75/1 and 75/3. Left to do: r=\"3\" on northwest-hall.column, northeast-hall.column, southwest-hall.column and southeast-hall.column; the plinths stay."),
("F008","fixed","The plinths and columns in all four halls have the same shape, size, class and drawing layer as those on 75/1."),
("F009","fixed","Both outer walls are one arc of radius 85, as on 75/5, and both ledges end in a half circle. The ends join.")]
json.dump({"format":"remapster-review-delta/1","summary":"The five maps now read as one hand: teleporters, plinths, wall crosses, doorways and round hall ends are drawn alike. Eight of the nine findings are fixed. What is left is low: the four hall columns on 75/2 are a little larger than on 75/1 and 75/3.","new":[],"changes":[dict(id=a,status=b,why=c) for a,b,c in w]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1 of 75 (Bhaflau Remnants)

Looked at the four changed maps whole and compared their new shapes with 75/1 and 75/5. Eight of nine findings are fixed, one low one stays open, and there is no new one.

- **Open, low: F007 on 75/2.** The plinths match 75/1. The four columns have radius 5, those on 75/1 and 75/3 radius 3.

## Unsure

- **Teleporters** are asked for as landmarks (Z-01), though signs for warps are "Not built yet" in the style guide. That the blue discs are teleporters is taken from the names on the maps and their look, not from the data.
- **Plinths** are not on the game map. All great halls now have them; the editors may prefer none.
- **Doorways of 75/4** are now simpler than the true shape, like those of the other maps.

## Seen, not raised

- 75/1 has gaps of 10 px at its doorways, the other maps 8 px, the true width.
- The stairs have four lines on 75/2 and 75/5 and five on the others.
- The bowl in the north hall of 75/5 is marked as a hole (`wall-4`). Whether it is a pit instead (W-12) is for that map's own reviewer.
""")
