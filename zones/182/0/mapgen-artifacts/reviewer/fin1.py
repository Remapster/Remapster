import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both findings are fixed and nothing new came up. The way from the north walkway through the gate to the south arena is open and reads at once, and the ledges nobody reaches step back all the way round."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"The frames and all lines across the way are gone; the deck is plain floor between its two side walls, which meet the arena's rim (H-9, H-10)."},
{"id":"F002","status":"fixed","why":"The end lines stay full only between the parapets; the six pieces across the ledges (wall-14 to wall-19) are pale and join both ways with no gap (D-3, D-4, E-3, L-3, L-4, H-1, H-2, I-1, I-2)."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r='out/report.md'; s=open(r).read()
for a,b in [("# Review r0 of","# Review r1 of"),
("Two findings: one medium (decorator, the drawbridge), one low (cartographer, dark ends across the unreached ledges).","The two findings of r0, F001 (drawbridge) and F002 (dark ends across the unreached ledges), are fixed. Nothing new."),
(" Low finding on the end line."," Its line is pale across the ledges now (F002 fixed)."),
(" Same low finding."," Fixed likewise."),
("the drawbridge looks like a barrier. Raised, medium.","the drawbridge is plain open floor now (F001 fixed). Walked again in r1.")]:
    assert a in s,a; s=s.replace(a,b)
open(r,'w').write(s)
