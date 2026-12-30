import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The map has what the ticket asks for: the open west way at I-8 is named Ra'Kaznar Turris and has its arrow. Cirdas Caverns now points with a leader into the chamber it names. Walls, floors and doors are unchanged and clean; nothing is open."
d["new"]=[]
d["changes"]=[{"id":"F003","status":"fixed","why":"The name lies east of both chambers, and a slanted leader ends with its dot in the middle of the chamber in J-8, crossing only that chamber's outline. It no longer reads as the name of the chamber in J-7, and it keeps about 14 px from the hall in L-7."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r=r.replace("# Review r1, map","# Review r2, map")
a=r.index("The 20 cells this"); b=r.index("## Routes")
r=r[:a]+"""The 16 cells this review needs were seen; all 84 were seen in r0. No new finding, and none is open.

- **I-8 (F001, fixed in r1)**: the west way has the name Ra'Kaznar Turris and an arrow. This is what the ticket asks for.
- **J-8 (F002, fixed in r1)**: the teleport to Cirdas Caverns has a name.
- **J-7 (F003, fixed now)**: that name has moved east and has a leader into the chamber in J-8, so it no longer reads as the name of the chamber above.

"""+r[b:]
r=r.replace("Walked again in r1. Raised: Cirdas Caverns can be read as the name of the chamber in J-7.","Raised in r1: Cirdas Caverns could be read as the name of the chamber in J-7; its leader settles that. Walked again in r2: clean.")
r=r.replace("if not, only this label goes, and the new finding with it.","if not, only this label goes, with its leader.")
open('out/report.md','w').write(r)
