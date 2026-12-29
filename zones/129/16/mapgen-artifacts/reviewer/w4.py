import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['H-9']="unchanged: south wall, chasm pit and shelf ledge follow the data"
d['coverage']['I-9']="unchanged: southeast chasm is a closed pit, walls meet it on both sides"
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; L=open(p).read().split('\n')
L[0]="# Review r0 after the zone review, map 129/16 (Ghoyu's Reverie)"
L[2]="All 6 cells of this review looked at. F002 is fixed: the small hollow in I-8 is a filled pit. No new findings, none open."
L[8]="- **The hollow in I-8.** It is a pit now, as F002 asks, to match maps 3, 5 and 13 of the zone. I see map 16 only and did not compare them. `walkable.geojson` counts its bottom as floor, as in the chasms; nobody tested in play whether people can walk in from the northwest, where it falls about 4 yalm over 2 to 3 yalm."
open(p,'w').write('\n'.join(L))
