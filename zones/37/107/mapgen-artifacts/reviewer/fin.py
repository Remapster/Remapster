import json,re
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The arena, its two ramps, the doorways, walkways and round platforms are where the data has them, every way is open and the rim is closed, as the map has no exit. The eight outer bays nobody can reach now step back with pale lines, so the ticket's change is in the map. One low blemish is left, for compose: the open ends of the ledges and handrails are cut off square."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"In the finished map the four outer bays of each chamber have lines at half opacity (wall-t96f8b.2 and wall-tbc3e5.2, data-unreached=\"1\") and plain floor. The two northern bays of each chamber and the pit outlines wall-1 and wall-4 keep full lines. The pieces meet on the pit's outline with no gap or stub."},
{"id":"F002","status":"open","why":"Still so at zoom 8 and 10: the free ends of ledge-t4da48, ledge-tb89ab, ledge-1 and ledge-2 and the north ends of wall-2, wall-3, wall-5 and wall-6 keep 3 px and end square. It is compose's or the editors' to settle; no role has to act."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';t=open(p).read()
t=t.replace("The map is clear and true to the data. Two low findings: full-strength lines round the bays nobody can reach, and square open ends of ledges and handrails.",
"The map is clear and true to the data. The ticket's change is in it: the four outer bays of each chamber have pale lines, all else keeps its strength (F001 fixed). One low finding stays open, for compose: square open ends of ledges and handrails (F002). Nothing new.")
t=re.sub(r"- The four outer bays of each chamber: no way in\..*","- The four outer bays of each chamber (F-10, G-10, F-11, G-11; I-10, J-10, I-11, J-11): no way in, and the pale lines now say so. They no longer read as rooms with a missing door.",t)
t=t.replace("## Checks\n\n","## Checks\n\n- The thin line across each walkway at y 1247 in the cell pictures is the edge of floor-2 and floor-3 in the overlay. The west walkway, cropped without the overlay, has no line there, and the whole map shows none in the east.\n")
open(p,'w').write(t)
