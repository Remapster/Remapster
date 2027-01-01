import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='one-way-size':
        e['applies_to']['box']=[984,948,1004,970]
        e['text']="The one-way arrow oneway.fork is 33.6 by 12 px, size 0.3 of the stencil (L-06), as ticket-2026-12-31 asks. This replaces the stencil's own size of F003. It crosses ledge-1 square at (991,961), tail on the upper south-west level, head on the lower north-east level, with floor free all round it."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 68/6, regeneration run, round r0

## Remarks
- ticket-2026-12-31 (the arrow at the fork is too large): done. `oneway.fork` was 72.8 by 26 px and is now 33.6 by 12 px, as on 68/1 and 68/2. It is turned to cross the ledge squarely at (991,961): the tail lies on the upper level, towards the passage to 68/7, and the head on the lower level in the north-east. It touches no wall, and more than 2 px of floor is free on both sides.

There were no open findings. Nothing else was changed.

## On the map, as before
- **Pool** (`water.pool`): the water east in the north chamber, in the pond colour, as the game map draws it green.
- **Exit label**: Wajaom Woodlands, on two lines where the game map prints it.

The game map has no other landmark or name. The climb in the south is a ramp, so there are no stairs. The plants and hanging roots in the cave are left out (L-09).

## Unsure
- F003 of an earlier run asked for a larger arrow. The new remark goes before it.
- That the ledge works one way only comes from the data: about 3.5 yalm high, with no way back up found by the simulated walker. It was not tried in the game.
""")
