import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({"K-10":"the field's east edge joins the ledge; clean","J-11":"drop-southeast is gone, the flat field is open right across","K-11":"field corner clean, nothing left of the arrow"})
d['summary']="The five red arrows, the exit arrow and the second range in I-9 are gone, and nothing else in the drawing or the decor changed. The map matches this zone at every place where it differs from the original. Only the tone seams on Thousandfall Ridge are left, which are for compose."
d['changes']=[
{"id":"F003","status":"fixed","why":"All five arrows are gone in J-11, K-5, L-8, I-7 and H-9, and nothing is left at their spots. fall-west and fall-south stayed. The name Bearclaw Pinnacle is clear now."},
{"id":"F004","status":"fixed","why":"Shaft and head are both gone; I-7 and J-7 are bare land there."},
{"id":"F005","status":"fixed","why":"Only bearclaw-pinnacle and its shade are left in I-9, as on the original, and each peak can be made out."},
{"id":"F002","status":"open","why":"Not changed: the dark strip at (787,1070) on flat floor and the straight edges at about x=757 and y=1172 are still there. It is for compose and the editors."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';t=open(p).read()
a=t.index('- New, all for');b=t.index('- The walls and floors are right')
t=t.replace('# Review r0 of','# Review r1 of')
a=t.index('- New, all for');b=t.index('- The walls and floors are right')
t=t[:a]+"""- Fixed by the `decorator`: F003 (five small red arrows without a drop), F004 (an exit arrow without a way in I-7) and F005 (the range in I-9 drawn twice). Nothing else in the decor changed.
- F002 (`compose`) is still open: hard tone seams on the flat top of Thousandfall Ridge. It goes to the editors.
- No new findings.
"""+t[b:]
for x,y in [("clear; raised the red arrow in the closed arm.","clear; the red arrow in the closed arm (F003) is gone."),
("clear; raised the red arrow on the flat ground of J-11.","clear; the red arrow on the flat ground of J-11 (F003) is gone."),
("a dead end closed all round; raised the arrows east and south of it.","a dead end closed all round; the arrows east and south of it (F003, F004) are gone."),
("- `labels`: Bearclaw Pinnacle touches `drop-pinnacle-north`; it goes with that arrow.","- `labels`: both are clear."),
("- The range in I-9: I ask to keep the original's drawing, as the ticket says its changes stay.","- The range in I-9 is the original's drawing, as the ticket says its changes stay."),
("I read only the 40 tallest","In r0 I read only the 40 tallest")]:
    assert x in t,x
    t=t.replace(x,y)
open(p,'w').write(t)
