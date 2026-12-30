import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both remarks are followed: the two largest openings are brown pits with their lines unmoved, and the four tiny openings are gone. The gate at the exit to the Spire has its side walls, and the free wall ends now taper. The map reads clearly and there is no new finding."
d['remarks']={"cartographer:large-openings-are-pits":"followed","cartographer:no-tiny-openings":"followed"}
d['new']=[]
d['changes']=[
{"id":"F007","status":"fixed","why":"The free ends of wall-1 to wall-16 now taper. Only the west foot of wall-11 at about (1444,773) is still square: it is a stub of about 5 px beside the upright, which W-10 counts as meeting a line."},
{"id":"F008","status":"fixed","why":"wall-23 and wall-24 stand at y 992 where the height map has the thin wall, join the outline on both sides and leave about 10 px open between them. reach still gets through to the exit."}]
d['coverage']['K-6']="wall-t500c8 is a brown pit now, line unmoved, no strip left; the west foot of wall-11 ends square after a 5 px stub, which W-10 allows"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
