import json
p='out/review-delta.json'; d=json.load(open(p))
d['new']=[dict(role='cartographer',cell='H-8/d2',box=[1072,986,1102,998],ids=['wall-t4f240'],severity='low',category='design',title='The gate at the exit to the Spire has no side walls',
 text="Your handoff spire-gate asks about this. The height map and the 3D view show the same gate at the exit as at the three doors: a thin wall across the neck at y 992 with an opening between two posts. One kind of thing is drawn in one way (Z-01), so it should get the same two short built walls: from the outline at about x 1075 to 1083, and from about x 1093 to the outline at about x 1099. The way between them, about 10 px, stays open, as an exit must (E-01). Leave the outline and the floor past the exit as they are. Also in: I-8.")]
W={'F001':('fixed','All three doors have a short built wall on each side that joins the outline, and an opening about 10 px wide. reach still gets through.'),
'F002':('fixed','wall-16 stands on the gap in the walkable floor, from (829,752) to (858,752).'),
'F003':('fixed','wall-3, wall-8 and wall-11 run to their real ends, and the other walls the cartographer corrected fit their gaps too.'),
'F004':('fixed','All four mill towers are drawn as small circles with paper inside, each on its gap in the data and in its size.'),
'F005':('fixed','The three rings with four posts are drawn, in place and size as in the height map.'),
'F006':('fixed','The arrow slants across the grid line, reads well at normal size and is clear of both walls.'),
'F007':('open','Not changed: many free ends are still square. wall-3, which tapered at both ends before, and the new wall-16 are now square at both ends too. The free ends beside the three doors are rightly square.')}
d['changes']=[dict(id=k,status=s,why=w) for k,(s,w) in W.items()]
d['summary']="All six findings for the cartographer and the decorator are fixed, and nothing else got worse. The gate at the exit to the Spire could be drawn like the three doors, which is small. The square wall ends are left for compose."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
