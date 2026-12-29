import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['H-9']="unchanged: south wall, chasm pit and shelf ledge follow the data"
d['coverage']['I-9']="unchanged: southeast chasm is a closed pit, walls meet it on both sides"
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; L=open(p).read().split('\n')
L[0]="# Review r1, map 129/16 (Ghoyu's Reverie)"
L[2]="All 6 cells of this review looked at. F001 is fixed: the small hollow in I-8 has one closed thin outline. No new findings, none open."
L[8]="- **The hollow in I-8.** It is now closed all round, as its northwest side falls about 4 yalm over 2 to 3 yalm. The cartographer first took that side for walkable; nobody tested it in play."
open(p,'w').write('\n'.join(L))
