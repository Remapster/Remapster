import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The corridor of the north chamber is now open past its stairs and fades out to the east. The rest of the map is as it was approved. The open finding is fixed and nothing new was found."
d['new']=[]
d['changes']=[{"id":"F004","status":"fixed","why":"No wall stands behind the stairs any more. The corridor is open at x 960 between wall-55 and wall-56, and floor-57 carries its floor and walls on without a seam until they fade out by about x 994."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 259/3, after the second zone review

The seven cells asked for were looked at. F004 is fixed, and there is no new finding.

## Unsure of

- **Where the stairs lead.** The brief lists no exit at the east end of the north corridor, so the way fades out with no name. If it leads to another zone, it needs an exit label.
- **Stair lines.** They stop at x 953, though the flight climbs on in 3D. I left it so: the game map marks the flight only as far as x 960, and the piece beyond is the fading end.
- **Maps 2, 5 and 15** have the same corridor. They are not in my folder, so I could not compare the drawings.

## What the tools flagged

- doors and drops: the same as before, the open great gates, crates in the great hall and the ends of deck the pictures lack.
""")
