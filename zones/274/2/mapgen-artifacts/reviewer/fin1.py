import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The four Elevator labels now stand on the paper, one beside the way to each lift platform, and read well. Nothing else changed. Two low findings stay: the stray tone patches on the ramps to the diamond halls, for compose, and the recess in the west hall, for the cartographer."
d['changes']=[
{"id":"F001","status":"open","why":"compose drew the same patches again: all twelve ramps still show them"},
{"id":"F002","status":"fixed","why":"the label on the brown shaft is gone; its four successors stand on plain paper and read well"},
{"id":"F003","status":"open","why":"the wall still runs straight at x 521; the cartographer has not run since"},
{"id":"F004","status":"fixed","why":"four labels of the type door, one beside the way to each platform, about 8 px or more from the walls and clear of the grid lines; the 3 px shift of the north and south ones is right"}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('Unsure of:')
r="# Review of 274/2 after the zone review\n\nThe 27 cells asked for are looked at. F002 and F004 are fixed: four Elevator labels on the paper in place of the faint one in the shaft. F001 (compose) and F003 (cartographer) stay open, both low. Nothing new.\n\n274/1 is not in this folder, so I could not compare the labels with it, only with the places F004 gives.\n\n"+r[i:]
j=r.index('- **Elevator.**'); open('out/report.md','w').write(r[:j])
