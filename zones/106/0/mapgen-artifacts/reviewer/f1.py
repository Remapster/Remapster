import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The timber bridge is open at both ends, and the walls at the exits, the hill's ledges, the waterfall and the creek's west mouth are put right. Nothing new was found. Only the faint step edges of the height tone are left, for compose."
d['new']=[]
c=lambda i,s,w: dict(id=i,status=s,why=w)
d['changes']=[
c("F001","fixed","wall-24 starts at (724,962), the top of the bridge's east side; no line lies across the north mouth any more, and the south end is still open."),
c("F002","fixed","At the Palborough exit and both Oldton exits the walls end on the corners where the way past begins, and all three mouths are open."),
c("F003","fixed","ledge-tbb4c1, ledge-t0f342 and ledge-t9d25c run out in one stroke, and wall-24 ends on wall-1. The seven other ledges that were smoothed still follow their drops, and the ramps are open."),
c("F004","fixed","The waterfall's splash lies on the gorge water now, clear of wall-2 and the south bank."),
c("F005","fixed","The water fills the west mouth from wall-45 to wall-46 up to their ends, as on the game map."),
c("F006","open","The step edges still show faintly in I-4, J-4, J-5, I-5 and L-7, and also in K-6. It is for compose and has not been worked on."),
]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1, North Gustaberg (106/0)

All 45 cells of this review looked at. F001 to F005 are fixed; F006, low and for compose, stays open. No new findings.

Unsure of:

- **Oldton Movalpolis.** Two exits share one label, but only the east one has an arrow; the picture of E-05 shows one from each. A label can carry one only, so it is not raised.
- **Zegham Hill** is set in the type door, two sizes below a region. `svgq labels` flags its box, but the letters are clear of the lines.
- **Waterfall.** In its new place the symbol covers some of the north bank at the foot of the gorge. The symbol is taller than the gorge is wide, so it has to cover one bank.
- **West end of the gorge.** Right by the data, but crowded.
- **Drops.** The list of about 1,600 without a line was not gone through one by one.
""")
