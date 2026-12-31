import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"K-10":"unchanged; east ramp's stair still wholly in the low tone (F005, for compose)",
"L-10":"unchanged; passage over the ramp, its end closed, ramp's walls dashed under it; tone as in F005",
"K-11":"unchanged; two flights side by side, each inside its own walls",
"L-11":"merged wall keeps the curved corner and meets everywhere; two flights with a landing"})
d['summary']="The map is clear and true to the data, and the four findings for the roles are fixed: all three arms have their arrow, the dais reads as raised, the ramp's treads are even and the speck is gone. Only the tone of the east ramp is left, a blemish for compose."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"drop-south-arm crosses the edge at (1024, 918), points north, has the size of the other two and lies clear of them and of the ledge's corners"},
{"id":"F002","status":"fixed","why":"with floor-25 the dais and its stair are lighter than the hall and a soft shadow lies along its foot; it reads as raised"},
{"id":"F003","status":"fixed","why":"stair-west-foot-13 stands at x 586 from y 1305 to 1340; the flight is even"},
{"id":"F004","status":"fixed","why":"one line now runs from x 971 to 1077 and the speck is gone; the merged wall-t1a78b is unbroken round the passage up to its closed end and leaves no new gap"},
{"id":"F005","status":"open","why":"unchanged: the east flight is still wholly dark up to x 1517, the west one light down to x about 647; it is for compose"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r=r.replace("""# Review r0 of 10/101, The Shrouded Maw

All 76 cells looked at. Five findings: one medium (decorator), three low for the cartographer and the decorator, one low for compose.
""","""# Review r1 of 10/101, The Shrouded Maw

r1: 30 cells looked at again. F001 to F004 are fixed, F005 (low, for compose) is open, nothing new. The routes near the changes were walked again; the other lines are from r0, when all 76 cells were looked at.
""")
r=r.replace("Raised: a missing tread (E-10).","r1: the tread missing in r0 (F003) is there.")
r=r.replace("Raised: its tone changes elsewhere than on the west ramp.","Open: its tone changes elsewhere than on the west ramp (F005).")
r=r.replace("Reads as one way that ends at an edge. Raised: no arrow there.","r1: the way now ends at a red arrow down to the arena (F001).")
r=r.replace("Arrows and shadow show the drop.","Arrows and shadow show the drop; r1: the third arrow leaves the middle free.")
r=r.replace("Raised: the dais looks no higher than the hall.","r1: the dais now reads as raised (F002).")
r=r.replace("I ask for the arrow because the part is drawn as in use and leads to that edge.","It now has an arrow, because the part is drawn as in use and leads to that edge.")
open('out/report.md','w').write(r)
