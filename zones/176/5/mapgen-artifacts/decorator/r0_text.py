import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='no-water-drawn']
for e in h:
    if e['id']=='no-labels-no-landmarks':
        e['text']=e['text'].replace('holds only the two red one-way arrows','holds only the three ponds and the two red one-way arrows')
    if e['id']=='one-arrow-for-the-steps':
        e['text']="One red arrow, oneway.tunnel, stands for all four ledges on the way down to the south cavern, as two arrows do not fit in the tunnel. Its tail lies between ledge-3 and ledge-4, it crosses ledge-4, and its head lies on the floor below. For remark ticket-2026-12-31 it is now 0.65 of the stencil's size (L-06) and turned a little more to the south, so that floor stays free on both sides of its head. The game map does not show it. No stairs: each ledge is a single rock step without treads (F-08)."
h.insert(0,{"id":"ponds-drawn","for":["reviewer"],"text":"Three ponds fill the water that the cartographer cut out of the floor, for remark ticket-2026-12-31: pond.north-cavern, pond.bend and pond.south-cavern with the tunnel to 176/4. The game map draws plain ground there; by W-12 the floor data decides. This replaces the older handoff no-water-drawn. The fills run on under the banks on purpose, where the floor hides them, and end on the cave's wall lines. People wade through all three, so no line but the light shore crosses a way. The pond in the tunnel ends straight at y 1152, where this map's data ends. The small puddles, each under 50 square yalms, stay floor, as the remark allows.","applies_to":{"box":[744,632,1200,1345]}})
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 176/5, round r0 (regeneration ticket)

## Remarks

- **ticket-2026-12-31** (Bev): done, for the decorator's part.
  - **Water**: three ponds in `rm-f-pond` fill the water the cartographer cut out: `pond.north-cavern` (west half of the north cavern), `pond.bend` (the bend at H-7 and H-8) and `pond.south-cavern` (west half of the south cavern and the tunnel to 176/4). I compared the fills with the drawing: they cover all of the cut-out water and do not go past the cave's walls. The shore lines are the cartographer's.
  - **Puddles**: six small ones, each under 50 square yalms, stay floor, as the remark allows.
  - **Arrow at H-9**: `oneway.tunnel` is now 0.65 of the stencil's size, moved about 4 px west and turned from 108 to 100 degrees. Floor is free on both sides of its head, and it still crosses `ledge-4`.
- **drop-to-map-4-arrow** (Bev): done in the last run. `oneway.to-map-4` is unchanged.

No findings were open.

## What is there

- **Names and landmarks**: none. The game map shows only the cave's outline, the title and the compass. mapgen adds the last two.
- **Exits**: the brief lists none to another zone. The two passages get no label (E-04).
- **Stairs**: none. The four ledges are single rock steps without treads.

## Unsure

- The water in the tunnel to 176/4 ends in a straight line at y 1152, where this map's data ends, and plain floor follows for the short way past it. The cartographer chose this (handoff pool-at-cut). In the game the water bed seems to run on, so the line could be read as a real shore.
- I could not compare the ponds with those on maps 176/1 and 176/3, as they are not in this folder. Colour and class are those the remark names.
- The two red arrows now differ in size: 0.9 at the way to 176/4, where the remark gives both end points, and 0.65 in the tunnel.
- The tip of `oneway.to-map-4` still lies about 11 px past the end of the drawn floor, where the remark puts it.
""")
