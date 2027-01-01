import json
p='out/drawing.svg';s=open(p).read()
for i in('wall-tb05b3','wall-1','wall-t11b8c'):
    a=f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"';assert s.count(a)==1
    s=s.replace(a,a+' data-unreached="1"')
open(p,'w').write(s)
p='out/handoff.json';h=json.load(open(p))
h.insert(1,{"id":"low-court-pale","for":["decorator","reviewer"],"meant":True,"text":"Nobody gets down to the low court: an unseen wall stands on its edge. So its outer walls, the curved north wall and the two short sides, are pale (data-unreached), as remark ticket-2026-12-31 asks. The ledge, the hall's walls and the floor are unchanged, and no red arrow belongs here. The two columns in the court keep full lines, as the remark names the outer walls only; compare them with the other maps of the zone.","applies_to":{"box":[956,868,1092,936]}})
for e in h:
    if e['id']=='low-court-ledge': e['text']=e['text'].replace("so the line has no opening, and","and an unseen wall runs along the edge, so the line has no opening and nobody drops down; ")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
