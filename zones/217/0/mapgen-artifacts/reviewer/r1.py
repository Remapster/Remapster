import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="The gates in E-7 and D-11 have both their lines now, like the other two, and nothing else in the drawing changed. Only the name at the Maw in F-4 is left: it still stands far from it, a low finding for compose."
d["changes"]=[
{"id":"F002","status":"fixed","why":"Seen at zoom 8 beside the original: gate-west-1 in E-7 and gate-southwest-2 in D-11 are in, each gate is two lines straight across its way, and the other two lines and the openings in the walls are as before."},
{"id":"F003","status":"open","why":"The name has not moved: it is still centred at (770, 392), and svgq.py labels measures 88 px from its box to the Maw, with no leader. A better spot than the one the finding names: svgq.py labelspot finds room centred at (768, 462), box (700, 448) to (836, 476), 34 px from the Maw and clear of the lines. The name is also in labels.json now, with the old offset [2, -104]; for this spot the offset is [0, -36]."}]
json.dump(d,open(p,"w"),indent=1)
p="out/report.md"; s=open(p).read()
R=[("# Review r0 of 217/0","# Review r1 of 217/0"),
("Two findings. One is medium, for the decorator: the gates in E-7 and D-11 have only one of their two lines. One is low, for compose: the name Jugner Forest stands far from the Maw in F-4. The 11 spots and the whole map were compared with the original, the data and the game map.",
"One low finding is open, F003 for compose: the name Jugner Forest stands far from the Maw in F-4. F002 is fixed: the gates in E-7 and D-11 have both their lines now. In r0 the 11 spots and the whole map were compared with the original, the data and the game map; r1 looked at the 14 cells round the changes."),
("clear up to the gate in E-7. Raised: it has one line.","clear; the gate in E-7 has both lines since r1 (F002)."),
("clear up to the gate in D-11. Raised: it has one line.","clear; the gate in D-11 has both lines since r1 (F002)."),
("Raised: nothing ties the name Jugner Forest in F-3 to the Maw.","Still open: nothing ties the name Jugner Forest in F-3 to the Maw (F003)."),
("The spot the finding proposes, near (840, 464), is an example read off the picture. I did not test it with a tool.","`svgq.py labelspot` finds room centred at (768, 462), 34 px from the Maw. This replaces the spot that F003 first named. The name is now in labels.json too, so the decorator may be able to move it; whether compose would keep that I do not know.")]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
open(p,"w").write(s)
