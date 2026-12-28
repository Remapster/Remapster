import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='cabin-stairs-open-end':
        e['applies_to']['box']=[860,1563,974,1626]
        e['text']="The west flight is open at x 923 on purpose: people walk on there to the Lower Deck. Its north side ends at x 923, as the way turns north from the small landing. Its south side is the parapet, which goes on west to the cabin's wall at about x 862, as the remark west-flight asks. The way past (floor-4) goes on to x 883 and has the colour of the cabin floor round it."
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Cartographer, map 46/0, r0

## Remarks
- west-flight: done. The parapet along the south side of the stairwell (wall-t2e6bb, y 1626) now goes on west from x 923 to the cabin's west wall at about x 862, dashed. The rest of the remark was drawn already: the west arm only, the east side straight at x 1076, the arm open at x 923, and a short way past (floor-4, to x 883).
- cabin-dashed: still followed, nothing changed. The cabin's walls and stairwell show dashed; the upper deck is solid.

## Findings
None open. F001 and F003 stay as fixed.

Nothing else in the drawing changed. The change on master (title.json) was not touched.

## Unsure
- The parapet is one line at y 1626, its north face; its thickness (to y 1633) is not drawn.
- The way past has the colour of the cabin floor round it, so only the opening shows it.
- The cabin's front door _1a0 is open in the cabin's own dashed wall, but the solid outline of the wheelhouse above runs across in front of it. The check of the doors calls it shut. The approved original has the same, so it stayed.
""")
