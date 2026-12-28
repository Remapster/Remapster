import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['K-12']='unchanged'
d['summary']="The hills are now woods, as on the game map, and they keep clear of walls, coasts, ways and names. The drop on Tandjana Islet has its red arrow. Only the lines of the two bare islets are still stronger than the style guide asks."
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"wall-1 and wall-3 are still drawn at full strength; the cartographer has not run since. Still low."},
{"id":"F002","status":"fixed","why":"No hill stencil is left. 30 woods with data-tree=tree stand at the game map's groups, crowded inside and lighter at the edge; the four mountains stayed. The two woods moved by up to 30 px make room for the Jade Sepulcher name, which is fine."},
{"id":"F003","status":"fixed","why":"The red arrow crosses ledge-t1ce37 from the upper floor in the east to the lower ground in the west, clear of the pool and the walls, and the ledge line stays. The step measures 1.2 to 1.9 yalms and the data shows no barrier at the lip; the drop is likely, not proved."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review of 52/2, Bhaflau Thickets, after the zone review

F002 (woods) and F003 (red arrow) are fixed. F001 (lines of the two bare islets, low) is still open. No new finding.

## Unsure

- **Red arrow on Tandjana Islet**, ledge-t1ce37: the step at the line is 1.2 to 1.9 yalms (the reply to F003 gives about 20 to 16 for the slope as a whole), and the data has no barrier there. That people can drop down is likely, not proved. Somebody should try it in the game.
- **South edge of the mainland valley**, (1064, 1212) to (1114, 1230): the data has no barrier there. The wall follows the game map and the thicket in the 3D view.
- **Covered way south of the camp**, (1040, 1371) to (1058, 1429): it has a door (_1g2) but no exit in the data, so it ends without a name or an arrow.
- **Woods against 52/1**: I see only this map, so I checked the kind of tree (tree), not whether the two maps look alike side by side.
""")
