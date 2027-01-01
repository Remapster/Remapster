import json
p="out/review-delta.json";d=json.load(open(p))
d["coverage"]["L-9"]=d["coverage"]["L-10"]="only the pale arcs, as on the original"
d["summary"]="The two names of ways into Dynamis - Jeuno are gone with their leaders, and nothing else changed. The map follows its approved original and shows what Dynamis changes: the embassy rooms, the room over the north corridor, the two rooms beside the hall and both exits are gone. No fault is left open."
d["changes"]=[{"id":"F001","status":"fixed","why":"Neither label, dot nor leader is left at I-9, F-9, E-8, F-8, J-10 or K-10. Quadrangle and Upper Auction House stand as before."}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
p="out/report.md";r=open(p).read()
for a,b in [("# Review r0","# Review r1"),
(r[r.index("One finding, medium"):r.index("## Routes")],"No finding is left open. F001 is fixed: the labels Dynamis - Jeuno and Dynamis - Jeuno [D], taken over from the original, are gone with their leaders. Nothing else changed since r0. The remark quadrangle-pits-brown is still followed.\n\n"),
("The lower way ends at the dot of Dynamis - Jeuno [D], which reads as a way out: raised.","The lower way ends at a plain closed landing; the name that made it look like a way out is gone (F001)."),
("The dot of Dynamis - Jeuno in it reads as a way out: raised.","The name that made it look like a way out is gone (F001).")]:
    assert a in r; r=r.replace(a,b)
open(p,"w").write(r)
