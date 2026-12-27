import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The four small rooms are now crosses, as the data has them, and stay open to the corridors. Nothing else changed: all ways, the five doors and the passage to map 1 are open. No new findings."
d['changes']=[{"id":"F001","status":"fixed","why":"All four small rooms are straight-edged crosses with short, blunt arms that fit the texture and the traced walls; their openings to the corridor are still 12 px wide."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
s=s.split('\n',1)[1]
s=s.replace("No findings. All 16 cells were looked at against the heights, the texture and the game map.","""## After the small rooms were redrawn

F001 is fixed and there are no new findings. The four small rooms are crosses that fit the texture and the traced walls. The 11 cells listed for this review were looked at again.

I am unsure of one thing here: this folder has only map 3, so I could not compare the crosses with those on 177/2, 177/5, 177/6 and 177/9. The zone review can.

## From the first look at the whole map

These points still stand.""").replace("What I am unsure of:","What I was unsure of:")
open(p,'w').write("# Review r0 of 177/3, Ve'Lugannon Palace\n"+s)
