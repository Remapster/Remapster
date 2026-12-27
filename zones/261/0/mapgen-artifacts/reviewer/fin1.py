import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"J-10":"unchanged: south bay with its beach and shore line; wall-26 leaves it pale (F003)","K-10":"south coast is still pale from its start at the beach on (F003); no other change"})
d['summary']="Both faults for the decorator are put right: the ways round the two mounds show in full, and the sea has its name in wide capitals on open water. The floorplan has not changed and is sound. Only the pale south coast is left, a low finding for compose."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"Both trees are gone; the whole ring of floor and both of its walls show round wall-22 and wall-17, and reach lists no covered way any more."},
{"id":"F002","status":"fixed","why":"SENROH and SEA stand in wide capitals on two centred lines. The name lies on full water, 19 px clear of wall-25, and no horizontal grid line runs through a word. The move of 16 px right and 36 px down is no more than that needs."},
{"id":"F003","status":"open","why":"Not changed: wall-26 is still pale from the beach at about (1325, 1260) on, not only near its open end. It is for compose."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1, Ceizak Battlegrounds (261/0)

F001 (trees on the mounds) and F002 (lettering of the sea's name) are fixed. The decorator's changes touched nothing else, and there are no new findings.
F003, low, for compose, stays open: the south coast wall-26 is pale along nearly its whole length.

## What I am unsure of

- **F003.** I judge it by the picture and did not find out which step of compose makes the fade. It may be meant for an open end.
- **water-names.json.** I do not have this file. The label's first note said that the lake type came from it. If so, the file needs putting right, or the next run may bring the old lettering back.

## Looked at and left

The tools still list the same loose ends, doors, drops and gate towers as in r0. The floorplan is the same, so the reasons given there hold.
""")
