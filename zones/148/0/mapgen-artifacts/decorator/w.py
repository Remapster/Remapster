import json
H='out/handoff.json'; h=[x for x in json.load(open(H)) if x['id']!='small-one-way-arrows']
h.append({"id":"small-one-way-arrows","for":["reviewer"],"applies_to":{"box":[1176,838,1254,906]},"text":"The two rm-one-way arrows are drawn at 40 % of the stencil's size, against L-06. At full size (112 px long, head 21 px wide) they covered the walls, the ledges and the pond's edge, in tunnels 12 px wide. E-09 asks for room around the head. If a stencil may not be this small, the editors need to say what goes in so narrow a way. That nobody can climb the ledges at their sides is not proven (handoff ledges-one-way)."})
json.dump(h,open(H,'w'),indent=1,ensure_ascii=False)
json.dump([
{"id":"F002","reply":"partly","text":"Both arrows are there, across the cartographer's new ledges: one-way-south from the hall down to exit z442, one-way-north from the tunnel at door _441 down into the hall. Measured again: 1.3 to 1.7 yalm down in those directions in the middle of both ways. They are at 40 % of the stencil's size, which departs from L-06: at full size I tried them, and they covered walls, ledges and the pond's edge. Not proven: whether people can climb at the sides, where the cartographer found the rise split in two steps (I found no step over 1.0 yalm at x 1249). If they can, the arrows should go.","changed":["one-way-south","one-way-north"]},
{"id":"F003","reply":"fixed","text":"pond-edge now has the same points as the edges of floor-8 and floor-9, with no rounding, and lies on the decorations layer, above the floor, so that its whole 2 px show evenly. Its four ends stop 1 px short of the walls' middle line, inside the wall; the dot under the south wall is gone.","changed":["pond-edge"]},
{"id":"F004","reply":"fixed","text":"The ring has a radius of 4 px and its centre is 1 px further east, at (1238, 929). About 2 px of floor show between ring and wall.","changed":["idol-base","idol"]}
],open('out/replies.json','w'),indent=1)
R='out/report.md'; s=open(R).read().split('\n# Round r1')[0]
s+='''
# Round r1

- **F002**, partly: two red arrows across the new ledges, at 40 % of the stencil's size, as the full size hid the walls of these narrow tunnels.
- **F003**, fixed: the pond's edge follows the floor's points, even in width, and ends inside the walls.
- **F004**, fixed: the idol's ring is smaller and stands free of the wall.

Unsure: whether people can climb the two ledges at their sides. If they can, the arrows are wrong. Whether a stencil may be this small is for the editors.
'''
open(R,'w').write(s)
