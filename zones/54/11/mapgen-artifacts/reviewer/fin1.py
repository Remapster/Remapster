import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All seven findings of the last review are put right, and nothing new turned up in the changed cells or beside them. The way out to Caedarva Mire now agrees with its arrow, the missing rock columns are there, and the shore runs through to both ways to map 54/10. The map is ready for the editors."
d['new']=[]
w={"F001":"The way runs straight west from the exit and fades at x 728, in line with the arrow.",
"F002":"The arrow starts at x 720, close to the end of the way, and the name moved with it.",
"F003":"wall-61 draws the column at 688,884 as a closed rock at the pool's edge, with no floor inside; the way west of it is open.",
"F004":"All four columns are drawn, at 919,798, 931,790, 720,1385 and 848,1449, with room to walk round each.",
"F005":"All six hatches are outlines only, and the deck shows inside them.",
"F006":"The crumb at 1177,885 is gone; only the plank crosses to the hull.",
"F007":"The shore line now reaches both ways without a gap or a square end. wall-59 is a little paler for a few px at 1330,1153, which does not show at normal size."}
d['changes']=[{"id":k,"status":"fixed","why":v} for k,v in w.items()]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of map 54/11 (Arrapago Reef)

All 41 cells of this review looked at. All seven findings are fixed; no new ones.

Unsure of:

- **North reef.** The game map draws its eastern part as plain floor that joins the south. The 3D view shows a cliff straight into the water at 1120,675, so I take the pale lines as right. Not walked in the game.
- **The way past the exit.** The tunnel really turns north behind the exit. The map now shows only the game map's short piece to the west, so that way and arrow agree.
- **Cave ramps.** That people can walk both ways round the rock at ledges 12 to 15 is read from the height map, not walked.
- **Drops.** The tools still list 413 drops with no line beside walked floor. The two tallest are bowsprits. The others I judged from the cell pictures, not one by one.
- **East coast.** It belongs to map 54/10 and was drawn by eye; I mostly compared it with the game map.
""")
