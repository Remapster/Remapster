import json
p='out/handoff.json'; h=json.load(open(p))
T={1:((752,912),'on the west plateau, ground at 100 yalms',885),2:((1104,912),'in the north, ground at 20 yalms',887),3:((1008,1072),'in the middle, ground at 60 yalms',1043),4:((1232,1040),'in the east, ground at 0',1010),5:((880,1200),'in the south-west, ground at 40 yalms',1177),6:((1072,1296),'in the south, ground at 0',None)}
for e in h:
    for k,(c,w,n) in T.items():
        if e['id']==f'tower-{k}':
            e['text']=(f"Stone tower {w}. Its foot is centred at {c} in the data, about 24 px wide with its buttresses. Nothing of its plan is drawn, on purpose: no round room, no stairs (remark tower-rings-out). The snow runs on under it as plain floor, with no hole and no line. "
              +(f"The cliff line north of it is at about y {n}, {c[1]-n} px above the centre." if n else "No cliff line is close to the north of it.")
              +" The data has a room and stairs below the snow here, and drops of about 11 yalms along them; these are left out.")
            e['applies_to']={'box':[c[0]-14,c[1]-14,c[0]+14,c[1]+14]}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
for e in h:
    if 'tower' in json.dumps(e): print(e['id'],e['for'],e['text'][:200])
