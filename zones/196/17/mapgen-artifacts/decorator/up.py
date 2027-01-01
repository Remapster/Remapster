import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='ceiling-opening':
        e['text']="The ceiling has a round opening above this spot, and the marker land_h stands close by. The brief marks it as the foot of a drop from map 196/16, set by hand: people only arrive here. Nothing is drawn: the floor here is plain, and a hole gets no arrow (E-09)."
h.append({"id":"shelves-no-arrow","for":["reviewer"],"applies_to":{"box":[916,852,1068,950]},"text":"The three rock shelves in the north, west and east bays are closed and bare inside, as the remark shelf-outlines-closed asks. They get no red arrow and no decoration: nobody gets onto them, so there is no drop to show (E-09)."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("There were no remarks and no findings.","There were no remarks for the decorator and no findings. The remark shelf-outlines-closed is the cartographer's: in the new drawing all three rock shelves are closed against the cave wall, with bare paper inside. The decor and the empty label list fit it unchanged.")
r("- Red arrows at the three rock ledges: each terrace also joins the floor at its open end, so none is a one-way drop.","- Red arrows at the three rock shelves: they are closed all round and nobody gets onto them, so there is no drop to show (E-09).")
i=s.index("- The ceiling of the large cavern")
s=s[:i]+"- The ceiling of the large cavern has an opening near (992, 928), with the marker land_h close by. The brief marks it as the foot of a drop from map 196/16. Nothing is drawn there, as a hole gets no arrow (E-09); if the editors want the landing place shown, they need to say how.\n"
open(p,'w').write(s)
