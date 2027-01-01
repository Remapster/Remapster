import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("A clean, readable cave: the exit is open and named, the walls follow the rock, and pond, domes and ledges are in place. wall-6 now follows the foot of the rock at both corners. "
"Ticket-2026-12-31 is settled for this map as far as its data goes: no red arrows, as nothing shows that people get onto the North Terrace. Map 170/101 could not be opened here, and whether the walls go paler is an editor's decision.")
d['remarks']={"cartographer:ticket-2026-12-31":"followed","decorator:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"Looked at both corners: wall-6 and the edge of floor-3 run along the foot of the rock, at F-10 and, by the height grid every 4 px, at I-10 and H-10 too. No strip of rock shows as floor any more, and there is no second line."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
