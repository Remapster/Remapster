import json,re
p='out/drawing.svg'; s=open(p,encoding='utf-8',newline='').read()
floor=re.search(r'id="floor-1"[^>]* d="([^"]+)"',s).group(1)
for i in (1,2,3):
    m=re.search(rf'<path id="wall-{i}" [^>]*>',s); t=m.group(0)
    assert ' data-pit="1"' in t
    d=re.search(r' d="([^"]+)"',t).group(1)
    pts=set(re.findall(r'\d+,\d+',d))
    print(i,'ring in floor-1:',any(set(re.findall(r'\d+,\d+',r))==pts for r in floor.split('M')))
    s=s.replace(t,t.replace(' data-pit="1"',''))
open(p,'w',encoding='utf-8',newline='').write(s)
h=json.load(open('out/handoff.json'))
gate=("A black iron gate stands shut across the whole way here, at the door {d}, between two posts of black spires that fill the rest of the way up to the cliff on both sides. Seen in mg view from {seen} and from above. "
 "By R-03 it is two thin lines close together, straight across from cliff line to cliff line, at y {y}: the cliff lines cross that height at about x {a} and x {b}, so the way is narrower than 12 px and the space between the lines is 2.5 px. "
 "Walls and floor go on through it, and nothing in my drawing closes it. mg view does not say whether examining opens it or whether it needs something; that decides plain or golden yellow. The posts are not drawn.")
for e in h:
    if e['id']=='gate-north': e['text']=gate.format(d='_3s1',seen='the south',y=832,a=905.5,b=917)
    if e['id']=='gate-south': e['text']=gate.format(d='_3s0',seen='the north',y=1344,a=1097.5,b=1110)
h.append({"id":"ponds","for":["decorator","reviewer"],"text":"The three hollows wall-1 (1232, 848), wall-2 (944, 1328) and wall-3 (1040, 1104) have deep water at the bottom in the floor data, so they are ponds and no pits (W-12, F009). Each is one closed wall line without a mark, with no floor inside, and waits for the decorator's rm-f-pond fill along that line. Until then they show bare paper. The three small holes wall-85 to wall-87 are holes still."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F009","reply":"fixed","text":"wall-1, wall-2 and wall-3 have no data-pit mark any more. Each is the same closed line at the same place, and floor-1 has its hole there as before. I looked down into all three in mg view: bare dark rock, no ice or snow over the bottom, so the exception in W-12 does not apply. The fill with rm-f-pond is the decorator's (handoff ponds); until then they are bare paper. wall-85, wall-86 and wall-87 are unchanged.","changed":["wall-1","wall-2","wall-3"]}],open('out/replies.json','w'),indent=2)
