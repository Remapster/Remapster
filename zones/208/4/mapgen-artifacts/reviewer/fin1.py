import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The drop in the north tunnel now has its ledge and one red arrow, and both are right. The map is complete and reads well. Only two small blemishes for compose are left."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"ledge-1 runs along the top edge of the sill and joins wall-t38adc and wall-t22e02. The floor goes on on both sides, and the red arrow crosses from the high north to the low south, with its head on the lower ground, clear of both walls."},
{"id":"F002","status":"open","why":"Both walls still end at x 576 with full width and a square end; compose has not changed them."},
{"id":"F003","status":"open","why":"The faint band is still there at x 1066 from wall to wall, seen at zoom 16. The same floors meet at the exit lines in F-4 and D-4, where nothing changed."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of 208/4, Quicksand Caves

The 9 cells of this review looked at. F001 is fixed. F002 and F003, both low and for compose, stay open. Nothing new.

## Unsure of

- **The one-way drop in the north tunnel (F-4).** The map now says that people can come in from the Chamber of Oracles there but not go back that way. This rests on the height map and 3D: a rock face of 1.5 to 2 yalm. The walkable floor runs across it, but over a boulder beside it too. Somebody who can walk there in the game could settle it. If people can climb it, ledge-1 and one-way-1 should go.
- **The four floor plates (disc-1 to disc-4).** The game map does not draw them. I left them as allowed decoration; the editors may prefer plain floor.
- **The hole in the west hall.** Taken as a way down only, after the surveyor. The data does not say so.

## Looked at and fine

- reach lists exit z5su as not reachable. It is meant: ledge-1 closes the way up, and the reason holds as far as the data goes.
- lint's two loose ends are the open west end of the hall. Only their square shape is a finding, F002.
""")
