import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The two lava pools in the round chambers are now ochre up to their lines, and the chasm stays brown as a deep pit. Nothing else changed, and every way is open. One blemish is left for compose: the jump in tone on the climb over the chasm."
d['new']=[]
d['changes']=[
{"id":"F003","status":"open","why":"Nothing changed here: the tone still goes from plain to two shades lighter at one hard edge near (946, 924), and the ledge at (860, 948) is still plain."},
{"id":"F004","status":"fixed","why":"wall-tc3e3a and wall-t4ef87 have no pit mark any more and no brown fill. Their lines are as they were, and the three outlines of the chasm are still pits."},
{"id":"F005","status":"fixed","why":"Both pools are filled with rm-f-canopy up to their wall lines, with no strip of floor or paper between. Nothing was added in the chasm."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of the second loop, 63/8, Lebros Cavern

The 14 cells of this review were looked at. The two findings on the lava pools (F004, F005) are fixed. F003, low, for compose, is still open: the jump in tone on the climb over the chasm. No new finding.

## Unsure

- **Same look as the other maps.** The pools have the fill the zone review asked for, but my folder holds this map only. I did not compare them with 63/2, 63/4 or 63/10.
- **Floor at 50 yalm.** As in the last review: it is almost the colour of the bare paper. It follows from the tone rule, so I raise nothing.
- **Drops.** The check still lists 111 drops with no line beside walked floor; no wall line has moved. In the first review I judged only the 17 tallest, by their position. The other 94 are not checked one by one.
""")
