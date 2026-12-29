import json
same="Unchanged since r0 and still clean; the pool beside it touches nothing here."
d={"format":"remapster-review-delta/1",
"summary":"The pool in the east cave is now a pond with a thin edge towards the floor and the cave wall behind it. Nothing else changed, and nothing is left open.",
"remarks":{},
"coverage":{"I-7":"The pool is a pond up to the rock, its thin edge meets the wall at both ends, and the cave floor and tunnel stay open. The rest is as it was.",
"H-6":"North wall, dead-end tunnel and bridge landing unchanged and clean.","I-6":"North-east cave, both passages and the corner hollow unchanged and clean.",
"J-6":"Passage to 66/6 fades out, unchanged.","H-7":"Central rock, banks and plank bridges unchanged and clean.",
"H-8":"South bay and its hollows unchanged and clean.","I-8":"Corner hollow and passage to 66/4 unchanged and clean."},
"new":[],
"changes":[{"id":"F001","status":"fixed","why":"wall-20 has no pit mark and runs only along the rock, joined to wall-19 and wall-18; no brown fill is left."},
{"id":"F002","status":"fixed","why":"The pond fills the hollow up to the rock with no gap, and the thin water edge runs along the floor side only."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Unsure')
r="""# Review r1, map 66/3 (Mamool Ja Training Grounds)

The pool in the east cave (I-7/d3) is now drawn as a pond: F001 and F002 are fixed. The seven cells of this review are clean and nothing is open.

"""+r[i:]
r=r.replace("The surveyor, the cartographer and the decorator all took it for a dry hollow, as its surface is dark and clear. I judge it water","The surveyor took it for a dry hollow, as its surface is dark and clear. I judge it water, and the cartographer and decorator followed; I go")
open('out/report.md','w').write(r)
