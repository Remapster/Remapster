import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"gate-arrows","for":["reviewer"],"applies_to":{"box":[806,980,1068,1120]},
"text":"The red one-way arrows in the two stone gates follow the remarks west-gate-one-way and south-gate-one-way: out from the road to the street. They are the small arrow, 65 % of its size, as each opening is only about 10 px wide. The gates stay open, as the remarks ask."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s=s.replace("No remarks and no findings were open.","""Two remarks were new; no findings were open. Only the two arrows were added, the rest of the decor and all labels are as they were.

## Remarks
- west-gate-one-way: a red one-way arrow runs through the west gate, from the road in the south-west to the street in the north-east.
- south-gate-one-way: a red one-way arrow runs north through the south gate, from the road to the street.
- Both are the small arrow (65 %), as the openings are about 10 px wide. The gates, openings and roads are unchanged.
- The west arrow is turned 30 degrees up from east, a little flatter than square to the gate, so that its head stays clear of the street's north wall.""",1)
s=s.replace("## Drawn","## Drawn in the earlier run",1).replace("## Round r1","## Round r1 of the earlier run",1)
open(p,'w').write(s)
