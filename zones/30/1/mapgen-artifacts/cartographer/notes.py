import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='small-islands':
        e['text']+=" On that island the mound's line touches the island's outline at about (715, 1299): the outline follows pale-islands-edges, and the game map has the two lines meeting there as well."
h.append({"id":"cut-off-land-pale","for":["decorator","reviewer"],"applies_to":{"box":[845,685,1585,1138]},
"text":"Four pieces of land have pale lines but keep their floor (cut-off-land-unreached): the upper north valley (floor-3), the north-east land (floor-4), the shelf beside it (floor-6) and the shelf in the bay (floor-5). Nobody can reach them. The old wall-5 is split at (914, 841): wall-5 south of it has its full line, wall-52 north of it is pale. The hills' upper edges beside them and the short lines wall-12, wall-13 and wall-32 keep their full lines, so full and pale lines meet there on purpose."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
s=open('out/report.md').read()
i=s.index('## How it is drawn')
s='''# Riverne - Site #A01, map 30/1, round r0 of the regeneration

## This round

- cut-off-land-unreached: done. data-unreached="1" is on wall-4, wall-6, wall-7, wall-8, wall-14, wall-15 and wall-31, and on the northern part of wall-5. That line is split at (914, 841): the southern part is still wall-5 with its full line, the northern part is the new wall-52. No floor and no shape moved.
- pale-islands-edges: done, by the points of the remark. wall-38 now has the corner by (733, 1328), and the east side of wall-46 is at about x 913. The mound (wall-37) did not move.

Nothing else in the drawing changed. There were no findings.

'''+s[i:]
s=s.replace('It is drawn as a slanting coast, as on the game map.','It now has the corner that pale-islands-edges asks for.')
s=s.rstrip()+'''
- The mound's line and the new outline of its island touch at about (715, 1299). Both are as the remark asks, and the game map has them meeting there too.
- The short full lines wall-12, wall-13 and wall-32 end on pale shelves. The remark keeps them full; at the bay shelf the change from full to pale is easy to see.
'''
open('out/report.md','w').write(s)
