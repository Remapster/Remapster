import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='bamboo-all-round':
        e['text']+=" In the north-east corner the wood stops short of the frame: see title-and-compass-room."
    if e['id']=='title-and-compass-room':
        e['applies_to']={'box':[1350,64,1984,413]}
        e['text']="The wood now leaves the north-east corner free, L-1 to O-3. The untrimmed texture map shows bare grass there, from about x 1495 to the east edge and down to y 413. The wood's edge follows that grass in the south; in the west the gap is up to about 145 px wider than the grass, to make room for the title. Bamboo still closes the ring between this corner and the pond. In the preview 557 x 131 px with 16 px round it is free of bamboo, for instance with its top left at (1411, 80). The preview draws no title or compass, so whether compose places them there is to be checked on the finished map."
    if e['id']=='rock-east-on-shore':
        e['applies_to']={'feature':'rock-east'}
        e['text']="The rock against the east bank is two shapes now: rock-east-fill, the paper, which ends at the inner edge of wall-1 (x 1441.5), and rock-east, the outline, open on its east side with both ends on wall-1. The half px is meant: at x 1441 a thin line of water showed between rock and shore, at x 1442 the fill lay on the wall."
json.dump(h,open(p,'w'),indent=2)
json.dump([{"id":"F001","reply":"fixed","text":"The outline of rock-east is open on its east side and its two ends stop on wall-1. The fill is a shape of its own, rock-east-fill, and ends at the inner edge of the wall, x 1441.5. The dark shore runs past the rock without a break. Shape and place of the rock are as before.","changed":["rock-east","rock-east-fill"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 291/104 (Reisenjima), round r0, regeneration ticket

## Remarks and findings
- `F001` and the first part of `ticket-2026-12-31`: done. The outline of rock-east is open on its east side and ends on wall-1; its fill, now the shape rock-east-fill, stops at the wall's inner edge. The shore runs past the rock unbroken.
- The second part of `ticket-2026-12-31`, room for the title: done in the north-east corner, L-1 to O-3. The untrimmed texture map shows bare grass there, so the gap is mostly true. 557 x 131 px with 16 px round it is free in the preview.
- `wood-round-the-arena`: still followed. Bamboo stands all round the pond, also between it and the free corner, and is open only where the stream leaves in the south.

## Unchanged
- Water, the small rock, the tufts, and the empty labels.json: the data has no exit or name here.

## Unsure
- The preview draws no title or compass. Whether compose now places them has to be seen on the finished map.
- West of the grass, from about x 1350 to 1495, the gap takes away bamboo that the texture map shows. The full-size title needs that width.
- The inner edge of the wood is read by eye from the 3D pictures, as before.
- Whether people wade in the pond is not proven. It is drawn as water, as the cartographer asks.
""")
