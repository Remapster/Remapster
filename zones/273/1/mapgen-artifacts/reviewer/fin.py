import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The rock bridge over the middle hall now has one uneven line on each side, along the points of the remark hall-bridge-shape, with no square corner or flat shelf left. The rest of the map is complete and reads well, and nothing new was found. Only the faint hooks at the exit ends (F004, low, compose) remain."
d["remarks"]={"cartographer:hall-bridge-shape":"followed"}
d["changes"]=[{"id":"F004","status":"open","why":"Unchanged: the faint hook at Yorcia Weald still runs from (1398,1151) some 7 px east into the open end, and one stands at the lower corner of the end at Morimar Basalt Fields, about (1433,690)."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r="""# Review r0, map 273/1 Woh Gates

All 55 cells of this review looked at, and the whole map walked again. Nothing new was found. The remark hall-bridge-shape is followed: each side of the rock bridge in I-7 and J-7 is one uneven line along the points of the remark, the square corners and the shelves at y 887 and y 905 are gone, the bridge is about 12 px wide at its narrowest and open from north to south, and both covered lines end on its sides. The new sides also fit the slant of the height map and the game map. The exit at D-8 is as the editors' remarks ask. F004 (faint hooks at the exit ends) stays open, low, for compose.

The checks flag three doors and three small drops. Doors _7l0, _7l1 and _7l2 stand in open ways; the box of _7l1 is only wider than its tunnel. The drops are 1.1 yalm high and at most 3.3 yalm long, too small for a line to help.

"""+r[r.index('## Routes'):]
r=r.replace("open all the way. The faint lines across the bridge are the hall's walls under it.","open all the way. The bridge reads as a natural rock bridge; the two faint lines across it are the hall's walls under it.")
r=r.replace("so no red arrow there is right as far as the data goes.","so leaving out the red arrow is right as far as the data goes. Short gaps at the outer corners are left; whether people can drop there was not tried in the game.")
open('out/report.md','w').write(r)
