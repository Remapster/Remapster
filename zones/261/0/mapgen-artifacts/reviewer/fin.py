import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ways, clearings, beaches and coast follow the ground and the game map, and every exit is open. The giant tree is now of tree-adoulin like the woods, with its foot on the floor of the north glade, and all floor is kept. Only the pale south coast is left, a low finding for compose."
d['remarks']={"decorator:ticket-2026-12-31":"followed: giant-tree is rm-tree-adoulin; its foot is at (963, 667), 6 px north of the point named, which keeps its crown off wall-3, and only the trunk hides about 10 px of that wall. All floor is kept, also the glade past wall-31 and wall-32. No name stands at the teleport near (874, 1638), rightly: the brief marks it as a place where people only arrive, and N-02 gives those none."}
d['new']=[]
d['changes']=[
{"id":"F004","status":"accepted","why":"giant-tree is rm-tree-adoulin in its own size and matches the woods. The foot is at (963, 667), not (963, 673): it still stands on the glade's floor, and the crown ends above wall-3. About 10 px of the wall stay hidden behind the trunk; the line reads on past it on both sides, and freeing it in full would put the tree about 32 px from its real place."},
{"id":"F003","status":"open","why":"Still so: wall-26 pales from the beach at about (1325, 1260) on, not only near its open end at (1402, 1313), and the water beside it pales too. wall-23 does the same at its end in L-7. It is for compose."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes'); j=r.index('## What I am unsure of'); k=r.index('## Looked at and left')
head="""# Review r0, Ceizak Battlegrounds (261/0), regeneration ticket of 2026-12-31

I looked at all 44 cells. There is no new finding. F004 is accepted; F003, low, for compose, is still open.

- **Giant tree (F004, ticket-2026-12-31):** it is rm-tree-adoulin now. Its foot is at (963, 667), 6 px north of the point asked for, on the glade's floor. The crown is clear of wall-3; the trunk hides about 10 px of it.
- **Floor:** all kept, also the glade past its block at H-6. `drawing.svg` is the same file as in the last review.
- **Teleport in G-13:** no name. The brief marks it as a place where people only arrive, and N-02 gives those none.

"""
uns="""## What I am unsure of

- **The teleport at (874, 1638).** Its mark was set by hand. If people do leave from there, it needs "Sih Gates" in the type door. An editor who knows the game can settle it.
- **The glade's north wall.** The ticket wants it free; about 10 px stay behind the trunk. I accept that, as a free wall would put the tree about 32 px from its real place.
- **F003.** I judge it by the picture and do not know which step of compose makes the fade. It may be meant for open ends.

"""
rest=r[k:]
rest=rest.replace("- drops: the tallest listed are tree trunks and roots on the banks behind the drawn walls. I did not look at each of the 353.","- drops: the tool lists 606, the tallest of them tree trunks and roots on the banks behind the drawn walls, as the last review found. I did not look at each.")
rest=rest.replace("- stops: the unseen walls lie in the three bays, along or just past the shore line.","- stops: kept from the last review, as the walls and floors have not changed: the unseen walls lie in the three bays, along or just past the shore line.")
rest+="\n- The brief's hollow with water at (1474, 914) is 8 square yalms at the coast line, too small to draw as a pond.\n- South-middle wood (H-10): it stops short of the south-east tip of the game map; the decorator's handoff explains it, and it reads as a wood.\n"
open('out/report.md','w').write(head+r[i:j]+uns+rest)
