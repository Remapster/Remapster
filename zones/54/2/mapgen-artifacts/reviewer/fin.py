import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The coast now has the strength of a wall and follows the cove of map 54/3 in the south-west. The path and its walls are unchanged and right. Only the low finding on the piece past the exit to Talacca Cove is left."
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"open","why":"floor-3 is unchanged: it still runs round the bend to (880, 1408) and fades out to the east, while the arrow points south-west. The cartographer has not run since."},
{"id":"F002","status":"fixed","why":"Held against a view of 54/3 from above: headland, cove, and south point of coast.south-west lie where that map has them, and the place of the jetty at (419, 1138) is sea."},
{"id":"F003","status":"fixed","why":"The four coast lines have full strength and join the reef's tips without gaps; the walls nobody reaches are still pale."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 54/2, after the zone review

F002 and F003 are fixed. F001 (low) stays open: the cartographer has not run since. Nothing new.

Unsure of:

- **Coast beyond the data.** coast.south, and coast.south-west below about y 1300, are still assumed. At full strength they look as certain as the measured shore. An editor may prefer less invented land there.
- **Caves of other maps.** The decorator says two of their tunnels reach north past coast.south-west, so they lie under the sea here. This map shows neither, so I raised nothing.
- **North side of the headland.** I judged it from a view from above, where tall cliffs look farther out than they are. It fits roughly, not to the px.
- **Wrecks, sea and west shore.** As in my last report: the timber is simplified and not on the game map, the sea rests on the data and the game map's tint, and the west shore counts as out of reach.
""")
