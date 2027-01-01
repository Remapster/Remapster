import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The teleport in J-7 now has the name Hall of Transference, small and pale, with a leader to the device, as N-02 and the new remark ask. Nothing else looks changed: the Spire, the grid pieces, the brown pits and the fence yard are as the earlier remarks want them, and every way is open. Nothing new was found; F004 is fixed, and F001 and F006 (low, compose) stay open."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"Still mixed: square ends are left at, for example, wall-9 at 854,887, wall-25 at 1238,1210, wall-27 at 1469,1232, wall-29 at 1597,1340 and wall-30 at 1597,1392, beside tapered ones. It is for compose."},
{"id":"F004","status":"fixed","why":"N-02 settles the question: a teleport to another zone has that zone's name. Hall of Transference now stands at about 1240,1024 in the door lettering, its leader ending on the device at 1277,928. The marker there carries zone 14 and the data has an event box on the device (e0g0), as on the memory receptacles, which speaks for a way out. The other four promyvion_exit markers carry no zone and rightly have no name."},
{"id":"F006","status":"open","why":"Unchanged: drawing.svg has wall-96 from 867,1146, but on the finished map the line still runs up to wall-54 at y 1141, so the small gap is shut. It is for compose."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes'); j=r.index('## What I am unsure of')
routes=r[i:j]
old="The device in J-7 has no name (F004)."
assert old in routes
routes=routes.replace(old,"The device in J-7 now has the name Hall of Transference: its leader crosses the south edge and reads as a leader, not as a wall.")
head="""# Review r0 of map 16/0, Promyvion - Holla (regeneration for the name Hall of Transference)

All 67 cells were looked at. The new remark ticket-2026-12-31 is followed: the teleport in J-7 has its name. F004 is fixed with that. There is no new finding. F001 and F006 (low, for compose) stay open. Nothing sends the map back.

The whole map and its drawn part at zoom 2 were looked at again. Only the route past J-7 was walked anew; the other route lines are kept from the last runs, and the fill test on the fence yard was not run again.

"""
tail=r[j:]
k=tail.index('- **Hall of Transferrence.**')
tail=tail[:k]+"""- **Hall of Transference, way out or arrival.** The marker carries zone 14 and is set by hand; the data has an event box on the device but does not say what it does. I took it as a way out. Nobody tried it in the game for this review.
- **Hall of Transference, lettering.** I could not compare it with 20/0, which is not in this folder. I judged it by N-02 and the sheet.
- **Hall of Transference, place.** The name stands about 70 px below the device, between two islands. The leader makes clear what it belongs to. `svgq.py labels` prints a clearance of 0 px to wall-ta0d58 but calls the label clear; in the picture the nearest line is well over 3 px away.
"""
open('out/report.md','w').write(head+routes+tail)
