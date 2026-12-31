import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='stairs-treads':
        e['text']="The ways up in three chambers have real steps, about 0.25 yalm high and 3.5 to 7 degrees wide, some 16 in a quarter turn (settled in F006). They show in 3D when looking uphill from low down, and in the height maps; from above or downhill they look smooth. One line every 7.5 degrees is 5 px apart in the middle of the flight."
h.append({"id":"se-stairs-go-on","for":["reviewer","cartographer"],"meant":True,"applies_to":{"box":[1196,1156,1236,1200]},
"text":"The south-east stairs go on west past x 1216 to 158/3 (seen in 3D with the whole zone), and their end is open, as the remark south-east-stairs-open asks. They have no dashes (E-03): the way on runs between the outer wall and the rim of the well, and both are solid lines there already, so dashes along them would not show. An arc beside them would stand for an edge that is not there. The north-east stairs have the dashes because their inner rim is not drawn past x 1216."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator, map 158/2, r0 of the run for the regeneration ticket

No remarks and no findings were open for the decorator. The changes made on master stay. **The decor and the label are unchanged**: they fit the floorplan as it is now.

- **South-east stairs**: the line across them at x 1216 is gone (remark south-east-stairs-open). The step lines on both sides of the gap still fit, and I put no line in its place.
- **No dashes there** (E-03): the stairs do go on to 158/3, but both rims are solid lines on that stretch, so dashes along them would not show.
- **North-east stairs**: the dashed arc along the inner rim, there from the start of this run, fits E-03: about 60 degrees on from the last step.
- **South-west stairs**: the step lines end at the rim of the pit and at the wall. The way on to 158/1 is drawn by its floor and needs no dashes.
- **Also on the map**: the faint tower outline and the name "Eleventh Floor", both where the game map has them. There is no water, and no exit to another zone.
- **Drops**: the four in the data are the holes in the hall's ceiling, which belong to 158/3. Holes get no arrow.

Checked: the preview of the whole map, the three stairs close up beside the texture, heights and game map, and the reports on decor, labels and leaders, which found nothing.

## Unsure of

- Whether the editors want some sign at the south-east stairs that they go on. Without dashes only the end of the step lines shows it.
- Whether the floor's name should be a label or belongs to the title.
- The two wells have different fills (pit in the south-west, hole in the south-east). That is the cartographer's open question to the editors.
""")
