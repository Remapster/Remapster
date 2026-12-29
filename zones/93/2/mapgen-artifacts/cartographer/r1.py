import re,json
p='out/drawing.svg'; s=open(p).read()
new={1:[(838,1118),(846,1116),(850,1118),(856,1123),(864,1120),(869,1117),(878,1117)],
3:[(887,1251),(879,1251),(872,1245),(863,1249),(853,1253)],
5:[(932,1162),(931,1168),(925,1175),(929,1185),(932,1190),(933,1195)],
7:[(798,1209),(798,1204),(797,1199),(803,1191),(800,1183),(797,1178),(795,1173)]}
for k,P in new.items():
    d='M'+' L'.join(f'{x},{y}' for x,y in P)
    s,n=re.subn(rf'(<path id="ledge-{k}"[^>]*? d=")[^"]*',lambda m:m[1]+d,s); assert n==1
    s,n=re.subn(rf'<path id="ledge-{k+1}"[^>]*/>\n','',s); assert n==1
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='hall-shelves':
        e['text']="The four ledges in the big west hall are the edges of rock shelves in the bulges of the wall, each one line from wall to wall. The ground falls about 2 to 3 yalms there. The lower terraces in front have no line: they are mostly slopes people walk up, and only their tips, about 12 px long, are steep. The game map shows none of this."
        e['meant']=True
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"Each pair is now one ledge from wall to wall: ledge-1 north, ledge-3 south, ledge-5 east, ledge-7 west; ledge-2, -4, -6 and -8 are gone. The gap was my misreading of a narrow, less steep spot: in the north the ground still falls about 1.6 yalms within 2 px there, and more beside it. I measured that spot closely in the north only; the other three sides are the same piece of rock turned. I have not seen the drawings of 93/14 and 93/18, so the likeness to them is for the reviewer to check.","changed":[f"ledge-{i}" for i in range(1,9)]}],open('out/replies.json','w'),indent=1)
