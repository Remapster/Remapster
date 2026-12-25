import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['H-9']='gallery and arena wall run on behind the three stands; the ends of the thin stand outlines lie on top of the dark wall, as in the north'
d['coverage']['H-7']+='; the outline ends lie on top of the dark wall'
d['coverage']['I-9']='south-east corner of the gallery, laid floor, both edges join cleanly'
d['summary']="The map now shows the way out: the west end is open, the way past it fades out, and the label with its arrow stands beside it. The gallery is laid floor all the way round and runs on over both corridors, and the stands are drawn as decoration. Two blemishes are left: the ends of the stand outlines lie on the arena's wall, and the drop from the gallery has no shadow."
d['new']=[
{"role":"decorator","cell":"H-7/a4","box":[963,945,1085,951],"ids":["stand-nw","stand-n","stand-ne","stand-sw","stand-s","stand-se"],"severity":"low","category":"design",
 "title":"The ends of the six stand outlines lie on top of the arena's wall",
 "text":"The thin brown sides of the stands end at y 948 in the north and y 1100 in the south. With their round ends they reach the middle of the dark wall wall-ta79d1 (y 947 and y 1101) and show as light brown dots on it; the paper fill also covers about 0.5 px of the wall. Where a lighter line meets a wall, the wall lies on top (W-04). Right: the wall is whole, and the sides end at its inner edge (y 948.5 and y 1099.5), their round ends counted in, with no gap of lighter floor. A fill of its own that ends exactly at that edge, beside the outline, would do both. Place, width and depth of the stands stay. Also in: H-9."},
{"role":"compose","cell":"H-8","box":[947,947,1101,1101],"ids":["wall-ta79d1"],"severity":"low","category":"missing",
 "title":"No shadow at the foot of the drop from the gallery to the arena",
 "text":"The gallery (floor-5, level 1) lies about 6 yalm above the arena (floor-1), and wall-ta79d1 stands on that drop. H-06 asks for a soft shadow on the lower ground along the foot of every drop, but the finished map has none: the group shading.gen.drops is empty, and the floor right at the wall has the same colour as the middle of the arena and as the gallery. So nothing but the dashes in the corridors tells that the gallery is higher. Right: the soft shadow of H-06 on the arena's side of wall-ta79d1. Perhaps compose does not see the drop because the gallery's height is not in the walkable floor it reads; that is a guess. Also in: G-7, H-7, I-7, G-8, I-8, G-9, H-9, I-9."}]
d['changes']=[{"id":i,"status":"fixed","why":w} for i,w in [
("F001","The zone review settled it: it counts as an exit. The west end is open, and the name and the arrow are on the map."),
("F002","No lighter border shows between fill and outline any more. The outline ends, which now lie on the wall, are a new finding."),
("F003","The label reads 'Aht Urhgan' over 'Whitegate', as on the game map, within the place where that prints it. The arrow points west and starts 4 px past the end of the drawn way. Both are clear of all lines."),
("F004","No wall crosses at x 856. The floor goes on 40 px to the west and fades out, with dashed sides."),
("F005","The ring is laid floor all the way round, both edges are unbroken squares, and the corridor sides are dashed below it. The view in 3D shows the ledge above the arena's wall."),
("F006","The six wall outlines are gone, and the arena's wall runs on unbroken behind the stands."),
("F007","Paper fill, thin brown outline, open towards the wall, and 16 px deep as on the game map. 71/2 cannot be seen from here, so the likeness is judged by the finding's description."),
]]
json.dump(d,open(p,'w'),indent=1)
