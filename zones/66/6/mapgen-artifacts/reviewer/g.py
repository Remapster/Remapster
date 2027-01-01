import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The map has what the regeneration ticket asks for: each of the 26 small bridges has a solid line along its edge towards the hall, which joins the terrace edge on both sides, and the faint lines under the bridges are still there. All ways, ramps and passages are open. No new findings."
d['new']=[]
d['changes']=[{"id":"F003","status":"fixed","why":"Seen in close crops of all three halls: ledge-105 to ledge-130 join the two ledge ends at each of the 26 bridges. The short ends are open, and the light floors and the faint lines are unchanged. lint names no free end at a bridge any more. This is not the same point as F001: that one was about bridges that were not drawn at all, and its fix still holds."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes'); j=r.index('## Unsure')
routes=r[i:j].replace("The bridges lie between open line ends, and the terrace edge looks broken there: raised.","The bridges have their line towards the hall now, and the terrace edge reads as one line; only the ramp is open.").replace("the same bridges in the east hall: raised","the bridges in the east hall are closed towards the hall too").replace("the same bridges in the south-west hall: raised","the bridges in the south-west hall are closed towards the hall too")
assert 'raised' not in routes
open('out/report.md','w').write("""# Review r1 of 66/6, for the regeneration ticket on the small bridges

The map has the change the ticket asks for. All 26 small bridges have a solid line along their edge towards the hall, and the faint lines under them stay. F003 is fixed. No new findings.

F003 is not a duplicate of F001: F001 was about bridges that were not drawn, F003 about the line along their edge. F001 stays fixed.

Checks: doors, reach, drops and decor-check are clean; labels and leaders were clean in r0, and the map has none. lint lists 13 loose ends: the three ramps, the low step and the six chamber ledges, which are meant.

"""+routes+"""## Unsure

- I have only this map here. Whether the bridges look the same as on 66/4 is for the zone review.
- The bridges are small: beside the new line a light strip of about 3 to 4 px stays. At zoom 2 it can still be seen.
- Whether people can jump from the terraces to the hall floor cannot be told from the data; no red arrow is drawn, and each hall has a ramp back up (E-09).
""")
