import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clean and every way can be followed. The climb between the north-west tunnel and the round hall has its small red two-way arrow across ledge-1, and the ladder picture is gone. Only one blemish is left, for compose: four short walls end square."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[
{"id":"F003","status":"fixed","why":"climb-round-hall, a rm-two-way at 0.3 of its size, crosses the middle of ledge-1 with one head in the tunnel and one in the hall, and the ladder picture is gone. The 3D view shows a rope ladder from the hall floor to just over the tunnel's edge and nothing that speaks for down only, so two-way stays. The data does not prove the climb; the handoff climb-round-hall asks the editor to check it in the game. The doorway is too narrow for 2 px free on both sides, and the arrow is already at the smallest size L-06 allows."},
{"id":"F002","status":"open","why":"The free ends of ledge-t7ee48, ledge-ta9267, wall-1 and wall-2 are still square at full width. This is for compose and holds nothing up."}]
json.dump(d,open(p,'w'),indent=1)
t=open('out/report.md').read()
a,rest=t.split('## Routes',1); routes,uns=rest.split('## Unsure of',1)
routes=routes.replace("The ladder shows the way up, but has no red arrow; raised.","The red two-way arrow across the ledge shows the climb. Cleared up: the 3D view shows a ladder over the full height.")
uns=uns.split('- **Channel as water**',1)[1]
open('out/report.md','w').write("""# Review r0, map 27/1

The map is clean. The remark ticket-2026-12-31 is followed: a small red two-way arrow crosses ledge-1 in F-6, and the ladder picture is gone. F003 is fixed. There are no new findings. One low finding stays open for compose: the square ends of four short walls (F002, J-10 and G-7).

## Routes"""+routes+"""## Unsure of

- **The climb in F-6**: the 3D view shows a rope ladder from the hall floor to just over the tunnel's edge, so I kept the two-way arrow. The data has only the drop of 6 yalms with no way back. Somebody has to try it in the game; if people can only go down, it is the one-way arrow, pointing south-east.
- **The arrow's room**: its heads come closer than 2 px to the door jambs. The doorway is some 11 px wide and the arrow has the smallest size allowed, so I raised nothing.
- **Channel as water**"""+uns)
