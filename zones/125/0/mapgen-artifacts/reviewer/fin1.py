import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All four medium findings are fixed: both ponds show, the cliff lines reach the dashed sides at the exit mouths, and every way to Quicksand Caves has an arrow or leader. Two blemishes are left: a thin strip of paper at the mouth to Korroloka Tunnel, and the square wall ends at the plateau ruin."
def c(i,s,w): return dict(id=i,status=s,why=w)
d['changes']=[
c("F001","fixed","both ponds show green with their edge; the rock's pond ends at the sheer top, and no gap shows between water and floor"),
c("F002","fixed","at all three mouths the cliff line reaches the first dash and the mouths stay open; the small strip of paper left at Korroloka Tunnel is a new, low finding"),
c("F003","fixed","the arrow points straight down and its tip ends just above Eastern Altepa Desert; the name of z3hk stands clear, 10 px beside the shaft"),
c("F004","fixed","z3hq has its own arrow, z3hs its own leader to the shared name, z3hu its own name and leader; the empty labels print nothing"),
c("F005","fixed","ledge, cliff and wall-23 meet in one point, and wall-23 follows the ledge of the texture"),
c("F006","open","the two wall ends are still square at full width; compose has not changed them")]
d['new']=[dict(role="cartographer",cell="M-8/c1",box=[1675,966,1684,983],ids=["floor-1","wall-139"],severity="low",category="correctness",title="A thin strip of paper between floor and cliff at the mouth to Korroloka Tunnel",
text="wall-139 now bends out by (1681, 973) and (1682, 979), but floor-1 still runs straight from (1676, 967) to (1681, 982). So a strip of bare paper up to about 3 px wide shows inside the wall. Right (W-01): the edge of floor-1 follows the wall line by (1677, 969), (1681, 973) and (1682, 979) to its end at (1679, 985).")]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r1, map 125/0 Western Altepa Desert

All 68 cells were looked at again. F001 to F005 are fixed. F006, for compose, is still open. One new low finding: a strip of paper up to about 3 px wide at the mouth to Korroloka Tunnel. No medium or worse is open.

What I am unsure of:

- **One-way arrow on the high plateau.** The drop to Scorchvale rests on the cartographer's heights. The height picture is over its range there, and I did not confirm the drop myself. Nobody has tried it in the game.
- **Empty labels.** The second arrow or leader of a shared name is a label with an empty text (z3hq, z3hs). It looks right on the map; whether anything that reads the finished map's labels minds an empty one, I cannot tell from here.
- **Square wall ends at the plateau ruin (F006).** I did not find the cause.

Fine although the tools list them:

- Label z3hk: only the empty corner of its box touches the cliff and the arrow of z3h0.
- Labels z3hq and z3hs: empty boxes.
- Arrow of z3ho: its shaft crosses the cliff, its head keeps about 3 px from it.
- Leader of z3he: the second line it crosses is the side of its own way.
- Leader of the oasis: it ends on the pond it names, not on floor.
- Loose ends, doors and drops: as in review r0.
""")
