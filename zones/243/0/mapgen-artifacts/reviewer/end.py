import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map has the pit fill the ticket asks for: the two wells beside the hall's stair and the five openings of the Quadrangle are closed, brown and filled up to their lines, and every walk, stair and door beside them stays open. The rest reads as on the game map and would guide a player. Only two small blemishes are left, both for compose: the Upper Jeuno arrow touches the exit hall's south wall, and three free wall ends are cut square."
d["remarks"]={}
d["new"]=[{"role":"compose","cell":"G-8/b4","box":[850,1060,895,1090],"ids":["wall-t234f1","wall-t6ae7c","wall-tb0e7e"],"severity":"low","category":"design",
"title":"Three free wall ends are cut off square",
"text":"wall-t234f1 at (855, 1066), wall-t6ae7c at (886, 1085) and wall-tb0e7e at (1165, 1098) end in the open floor beside stairs, with no other wall within 26 px (lint lists all three), and map.svg ends them square at full width. W-10 wants a wall line that ends in the open to taper to a point. If compose counts the stairs beside them as an opening in a built wall, the full width is meant and this can be accepted. What right looks like otherwise: the last 28 px of each taper. Also in: G-9, I-9."}]
d["changes"]=[{"id":"F014","status":"open","why":"Unchanged: the arrow's tip at about y 1424 still meets wall-16 at y 1426, and its wings lie over the ends of the dashed sides. It is for compose, so no role can fix it."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 243/0, Ru'Lude Gardens

The ticket's pit fill is there (W-12): seven pits, all closed, brown and filled up to their lines. Two are the wells beside the stair in the audience hall, five are the openings between the walks of the Quadrangle. No way, stair or door is shut by them. Nothing is left for a role. Two low findings are for compose: F014 (the Upper Jeuno arrow touches the exit hall's south wall) and a new one (three free wall ends are cut square).

## Unsure of

- **The five Quadrangle pits.** The data has no floor below them, so I read them as open shafts by W-12. The game map shades them only like the land outside, and they are now the darkest thing on the map. An editor may prefer bare paper there.
- **Not tried in the game.** That nobody can walk into the pits comes from the data (no walkable floor), not from a visit.
- **Two covered wells.** Two more wells at -7 lie beside the corridor north of the hall, near (1003, 774) and (1044, 774). The upper floor covers them, so I took them as not open and asked for no fill.
- **Square wall ends.** All three stand beside stairs. If that counts as an opening in a built wall, W-10 wants the full width and the finding can be accepted.
- **Accepted as before.** Upper Jeuno's descenders cross the grid line y 1472; the g of Quadrangle stands 1.8 px from the court stairs; the leaders cross more lines than N-11 allows, as those of the game map do; plaza, lower court and upper hall have nearly the same tone (H-01).
""")
