import json
p='out/handoff.json'; h=json.load(open(p))
h+=[{"id":"exit-on-water","for":["reviewer"],"meant":True,"applies_to":{"box":[1405,1100,1840,1205]},"text":"The exit label Eastern Adoulin and its arrow lie on the sea on purpose: the remark exit-eastern-adoulin gives the place. svgq.py labels reports it as over water. The data has no zone line there; the id exit.eastern-adoulin is mine."},
{"id":"banner-in-the-west","for":["reviewer"],"applies_to":{"box":[144,1219,544,1605]},"text":"The banner of Adoulin (N-16) stands in the west, at full size, though the exit to Eastern Adoulin is in the east: the east is sea, where this banner may not stand. It is the first place svgq.py banner gives, about 1100 px from that exit."}]
json.dump(h,open(p,'w'),indent=2)
json.dump([{"id":"F001","reply":"fixed","text":"canopy.5 stands 8 px farther west, its foot at (1039, 1217). It is now the smaller stencil tree-adoulin (remark adoulin-trees), so its crown ends about 12 px short of wall-20.","changed":["canopy.5"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Report, map 260/0, r0

A run for a regeneration ticket, going on from the finished map. Water, palms, the areas of the woods and the six older labels are unchanged.

## Remarks

- **adoulin-trees**: done. All eleven woods have `data-tree="tree-adoulin"`, their outlines unchanged. The five single trees are the same stencil, their feet where they were, but for canopy.5 (F001). They keep their ids canopy.1 to canopy.5. The stencil is a third smaller than the old crown, so the single trees are now about as large as those in the woods.
- **exit-eastern-adoulin**: done. The arrow starts at (1420, 1152), is 90 px long and points east; the name follows on one line from about x 1525. The shore line is as it was.

## Finding

- **F001**: fixed. canopy.5 stands 8 px farther west, clear of the wall.

## Ticket

- **Banner (N-16)**: the banner of Adoulin stands in the west, C-10 to D-12, at full size, on the first place that `svgq.py banner` gives.

## Unsure

- The banner is about 1100 px from the exit to Eastern Adoulin. All the free places the command listed are in the west, as the east is sea.
- `svgq.py labels` reports Eastern Adoulin as over water. The remark asks for that place.
- From the last run, still so: the sea's name is on two lines, though its given place has one; the arrows to Ceizak Battlegrounds are 180 to 210 px long; past both ends of the coast the sea goes on in a direction I chose.
''')
