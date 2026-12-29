import json
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("L1143,998 L1131,997 L1131,1002 L1124,999","L1143,998 L1128,999 L1124,999")
r("M1131,1002 L1124,999","M1124,999")
r("M1131,1002 L1131,997 L1143,998","M1124,999 L1128,999 L1143,998")
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='low-ledges':
        e['text']="The lines inside the floor are ledges of about 1.1 to 2.5 yalm that the game map does not draw. Their open ends are real gaps where people walk through: at (1053, 907), (983, 1025), (1020, 1033) and (1156, 971). The ledge at the south end of the east basin (y 998 to 1004) has no gap: see east-basin-south-end."
    if e['id']=='extra-basins':
        e['applies_to']['box']=[1064,744,1196,1004]
        e['text']="The basins in the north and the east are not on the game map, which draws hills there. Both are floor: people walk from the hollow into both and back, tried in the game client (remark both-basins-floor). A marker lies in the east one at (1164, 945). Hills of the game map must stay off this floor."
    if e['id']=='east-basin-open-ends':
        e['id']='east-basin-open-end'
        e['applies_to']['box']=[1138,910,1192,940]
        e['text']="The floor of the east basin ends open at y 924, without a wall: the data's floor ends there while the ground goes on (E-01, F-04). It is no exit and gets no arrow."
h.append({"id":"east-basin-south-end","for":["decorator","reviewer"],"applies_to":{"box":[1120,994,1192,1028]},"text":"The east basin ends in the south at ledge-10, one line from wall-6 to wall-5 without a gap (remark east-basin-south-ledge: nobody gets over it in the game client). The data has floor south of it down to y 1024; it is left out on purpose. The land there is bare paper, with no arrow."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
