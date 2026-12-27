import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="All three findings of r0 are fixed: the corridor runs openly into the east spiral stairs, the round platform is an even ring with its steps, and the basin has its neck and wider end. Nothing new was found; the map is complete, readable and close to the game map."
d["new"]=[]; d["remarks"]={}
d["J"]=0; del d["J"]
d["coverage"]["J-10"]="treads evenly spaced, dashed end wall of the lower floor right by F-07"
d["coverage"]["I-10"]="west half of the east stairs clean, treads evenly spaced"
d["changes"]=[
{"id":"F001","status":"fixed","why":"The arc across the mouth is gone and corridor and stairs join openly, as in the west. Ending the ring at (1256,1175) is better than the point I named: it meets the corridor's inner wall there with no gap."},
{"id":"F002","status":"fixed","why":"The platform is an even ring round (811,811), open only at the steps, with straight side walls and the treads between them. A radius of 16 px fits the rim in the height map."},
{"id":"F003","status":"fixed","why":"The basin has a narrow neck and a wider end behind the pillar bases, the water follows the new outline up to the line, and it keeps clear of the stairs."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1, map 158/1

F001, F002 and F003 are fixed. No new findings. The 20 cells asked for were looked at, and the whole map once more.

## What I am unsure of

- **East stairs (J-9).** The treads at the open mouth belong to the last part of the stairs, about 14 yalms above the floor the corridor runs onto. The edge of that part is no longer drawn there, on purpose, so that the way reads open. An editor may want another sign for stairs that wind over their own mouth.
- **Inner rings of the two stairs.** The west one is open to the north-west, the east one closed, because the east stairs cover the opening in the data. It is right by the data, but the two look different.
- **West stairs (F-10).** The upper end runs without a line into the corridor floor about 13 yalms below, as the data is cut there (E-01).
- **Basin (I-9).** Water or dry is not settled: the game map and the data's flag say water, the brief's table says plain ground. It is drawn as water.
""")
