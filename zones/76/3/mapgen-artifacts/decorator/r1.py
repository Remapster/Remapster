import re,json
p='out/decor.svg';s=open(p).read()
def sq(m):
    x,y=int(m[2]),int(m[3])
    return f'<path id="{m[1]}" data-layer="landmarks" class="rm-s-decoration" d="M{x-10},{y-10} L{x+10},{y-10} L{x+10},{y+10} L{x-10},{y+10} Z"/>'
s,n=re.subn(r'<circle id="(teleporter-[a-z-]+)" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="(\d+)" cy="(\d+)" r="10"/>',sq,s)
s,k=re.subn(r'(<circle id="teleporter-[a-z-]+-disc"[^>]*) r="5"/>',r'\1 r="6"/>',s)
s,j=re.subn(r'M1012,(\d+) L1036,',r'M1018,\1 L1030,',s)
print(n,k,j); assert (n,k,j)==(6,6,10)
open(p,'w').write(s)
ids=re.findall(r'id="(teleporter-[^"]+)"',s)
json.dump([
{"id":"F001","reply":"fixed","text":"Agreed. All six platforms are now a square of 20 by 20 px with a disc of radius 6 at its centre, both rm-s-decoration, no fill. The centres and ids are the same as before.","changed":ids},
{"id":"F002","reply":"fixed","text":"Agreed. The lines of both flights now run from x 1018 to 1030, over the steps only. Their y positions are the same as before.","changed":["stairs-north","stairs-south"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='teleporter-landmarks': e['text']=e['text'].replace('Six round landmarks stand','Six landmarks, each a square with a disc in it, stand')
json.dump(h,open('out/handoff.json','w'),indent=1)
