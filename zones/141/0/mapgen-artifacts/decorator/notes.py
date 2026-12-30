import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='south-exit-arrow':
        e['applies_to']['box']=[826,1200,1096,1344]
        e['text']="Moved for feedback south-exit-arrow-off-terrace. The arrow of z3x6 starts at (961, 1207) on the free land just south of the tunnel's dashed sides and points straight down to y 1255, not to about 1275 as the remark says: compose now writes Map #1 under the name, and both lines together only fit between the terrace's south wall and the grid line y=1344 with their top at y 1266. The short arrow has the smaller head (E-05). It does not start at the end of the drawn tunnel on purpose: that end lies under the terrace."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
s=s.replace("There were no remarks and no findings.","""One remark, no findings. This run changed only the south exit; the rest is as it was.

## Remark
- south-exit-arrow-off-terrace: done, with a shorter arrow. It starts at 961,1207 on the free land south of the tunnel and points straight down, touching no wall and no dashed line. It ends at y 1255, not at about 1275. The name is centred under it at x 961. Its second line, Map #1, is written by compose and needs room above the grid line y 1344 too, so the name had to start at y 1266. The dashed sides are unchanged.""")
s=s.replace("one Yughott Grotto for z3x6 in the south. Each arrow starts at the end of its drawn way.","one Yughott Grotto for z3x6 in the south. Each arrow starts at the end of its drawn way, except that of z3x6, which the remark places.")
s=s.replace("- The arrow of z3x6 points south, though the tunnel goes on east under the terrace.","- The arrow of z3x6 points south, though the tunnel goes on east under the terrace. It is 48 px long, the others 74 to 84, so its head is smaller. A longer one would run into the name.")
open(p,'w').write(s)
