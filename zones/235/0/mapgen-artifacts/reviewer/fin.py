import json
P='out/review-delta.json'; d=json.load(open(P))
for f in d['new']:
    if f['ids']==["truss-n.1"]:
        f['ids']=["truss-n.1","truss-s.1"]; f['title']="Two truss lines stop short of what they rest on"
        f['text']="truss-n.1 ends free in the water at about (506, 566), some 12 px before the bank line; truss-s.1 ends at (368, 1047), some 8 px before its foot truss-s.foot-1. On the game's map all four truss lines meet the cliff or a foot, and truss-n.2 and truss-s.2 do so here. Run both on along their own slant until they meet. Also in: C-8."
    if f['agent']=='cartographer' and 'wall-tfa195' in f['ids']:
        f['ids']=["wall-tfa195","wall-t12a57","wall-tf86d0","wall-t2c964"]; f['box']=[655,1260,756,1356]
        f['title']="The slots beside the shop stairs reach over the stair's foot"
        f['text']+=" The second stair, between shops 276 and 279, has the same fault: its slots start near (680, 1319) and (664, 1333), the holes only near (687, 1326) and (671, 1341). Also in: E-10, E-11."
d['new']+=[
 {"agent":"cartographer","cell":"C-8/b4","box":[326,1044,404,1118],"ids":["wall-te09bb"],"severity":"low","category":"design","title":"The bank line runs through the truss feet","text":"wall-te09bb is drawn across both feet of the southern trusses (truss-s.foot-1 and truss-s.foot-2), so each foot looks cut in two. The feet are solid blocks that lie over the bank, and on the game's map the bank line stops at their sides. Leave the line out where it passes under a foot: about (351, 1058) to (358, 1070), and (365, 1098) to (375, 1107). Also in: C-9."},
 {"agent":"decorator","cell":"C-9/b1","box":[346,1048,398,1106],"ids":["truss-s.foot-1","truss-s.foot-2"],"severity":"low","category":"missing","title":"The piece between the two truss feet is not drawn","text":"The game's map draws a third, narrower latticed bar between the two feet of the southern trusses, on the same slant, from about (350, 1090) to (392, 1054). Ours has open water there. Add its outline as a plain bar if the texture or the 3D view shows a thing there; if not, say so in the reply. Also in: C-8."}]
d['coverage']['C-15']="empty is right: the game's map has only a darker stain in its paper here"
d['coverage']['C-9']="bank right, but its line runs through the southern truss foot, and the bar between the feet is missing (findings)"
d['summary']="The map is accurate and easy to use: every exit, stair and shop door is open, and floors, water and landmarks agree with the data and the game's map. The one clear lack is the cliff outline round the West Gate, which the game's map and the data both have. The rest are blemishes: tight labels, leaders that start over their words, and small ends at the trusses and shop stairs."
json.dump(d,open(P,'w'),indent=1,ensure_ascii=False); print(len(d['coverage']),len(d['new']))
