import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"G-11":"ledge-324 lies on the rock seam at y 1385 to 1392; the way to Davoi stays open west of it, past tree-40","K-10":"ledge-325 lies on the rock seam and ends open at 1391,1325","K-11":"unchanged, outer wall joined","G-12":"unchanged, way to Davoi open","H-12":"ledge-323 runs along the measured step from the wall to 1010,1485; tree-41 is clear of it"})
d['new']=[]
d['changes']=[
{"id":"F006","status":"fixed","why":"The hill's outline runs on round the rock at K-7 with no floor inside, and the way round its east end is open."},
{"id":"F007","status":"fixed","why":"Both banks have a ledge at every place the finding lists, and ledge-322 is the bank at F-7. The lines lie on the seams of the height map, end open and keep clear of the trail."},
{"id":"F008","status":"fixed","why":"ledge-323 follows the rock step from wall-tb1474 to 1010,1485, and tree-41 has moved off it. The two like it, ledge-324 and ledge-325, lie on real steps of about 2.5 yalms too."}]
d['summary']="All three findings of r0 are fixed: the ridge south of Spore Hollow is closed, the sunken trail has its banks, and the rock step at Vadout Brook has its ledge. The ten changed remarks are still followed, every exit is open and named, and nothing new is wrong."
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes')
r="""# Review r1 of 104/0, Jugner Forest

F006, F007 and F008 are fixed. There is no new finding. The ten changed remarks are still followed.

"""+r[i:]
for a,b in [("Raised: the missing banks beside it.","The banks beside it are drawn now and leave the road free (F007)."),
("clear, the way between the posts is free.","clear. ledge-324 at G-11 leaves the west side of the way open, and the way between the posts is free."),
("Raised: the false gap in the ridge.","The ridge is closed now (F006), and people walk round its east end."),
("Raised: the rock step.","The rock step has its ledge (F008), and people walk round its open end."),
("- The trail's banks: the data has them as rock faces and W-05 asks for a line, but the game map draws none and no remark names them. The simulated walker finds a way back up near the drops it lists. An editor may prefer the trail without these lines.","- The trail's banks: W-05 asks for these lines, but the game map draws none and no remark names them. They add twenty short lines to the map. An editor may prefer the trail without them.\n- At G-11 tree-40 stands in the way to Davoi just beside the tip of ledge-324. The way still reads as open to me, so I raised nothing."),
("- Lint: nine loose ends, all at the four ramps or the open end of the crystal chain.","- Lint: 53 loose ends, all at the four ramps, the crystal chain or the open ends of the new ledges."),
("- Drops: 217 listed. I read the tallest and the ones round the trail, not every one.","- Drops: 208 listed. I compared the rock faces of barriers.geojson with the drawn lines instead of reading every one. What is left is small, or lies at trees, posts and the map's edge.")]:
    assert a in r,a
    r=r.replace(a,b)
open('out/report.md','w').write(r)
import re
print(len(d['coverage']),d.get('remarks'),re.findall(r'\bart\b',json.dumps(d)+r))
