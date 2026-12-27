import re,json
s=open('out/drawing.svg').read()
def pts(i):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,s)[1]
    return [tuple(map(int,p)) for p in re.findall(r'(-?\d+),(-?\d+)',d.split('Z')[0])]
area=lambda p:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
for f,l in(('floor-1','ledge-t38a64'),('floor-2','ledge-tfbbfe')):
    h=pts(l)
    if area(h)*area(pts(f))>0: h=h[::-1]
    sub=' M'+' L'.join('%d,%d'%q for q in h)+' Z'
    s=re.sub(r'(id="%s"[^>]* d="[^"]+)"'%f,lambda m:m[1]+sub+'"',s)
    s=s.replace(f'id="{l}" class="rm-s-wall" data-layer="walls"',f'id="{l}" class="rm-s-wall" data-layer="walls" data-pit="1"')
for i in('wall-t54279','floor-3','wall-td5a7f','floor-4'):
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s);assert n==1
s=s.replace('id="floor-13"','id="floor-13" data-covered="no"')
open('out/drawing.svg','w').write(s)
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('hollow-northwest','hollow-south')]
for e in h:
    if e['id']=='ring-breaks': e['text']="The ring path really breaks here. A steep rock neck joins the ends and nobody can walk it, so the shaft's line runs along the neck and the two ends of the path stay apart. The rock hump beside it, 3.9 to 6.4 yalms up, is left out: nobody reaches it (F-05)."
    if e['id']=='ring-breaks-south': e['text']="The same break as ring-breaks, mirrored; its hump is left out too."
t="A pit in the chamber floor, filled (W-12). The rock seen lies at -4.1 yalms. The data also has an unseen floor over it at -1.9 that people can stand on; it leads nowhere, so the pit has no floor drawn."
h+=[{"id":"pit-fill-northwest","for":["decorator","reviewer"],"meant":True,"text":t,"applies_to":{"box":[752,860,796,904]}},
    {"id":"pit-fill-south","for":["decorator","reviewer"],"meant":True,"text":"The same pit as pit-fill-northwest, in the southern chamber.","applies_to":{"box":[888,1264,932,1306]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
 {"id":"F002","reply":"fixed","text":"Both closed lines now have data-pit=\"1\", and the floor is taken out inside them, so compose fills them as pits.","changed":["ledge-t38a64","ledge-tfbbfe","floor-1","floor-2"]},
 {"id":"F001","reply":"fixed","text":"Both humps are gone, outline and floor. The ring's closed ends and wall-1 are unchanged.","changed":["wall-t54279","floor-3","wall-td5a7f","floor-4"]},
 {"id":"F003","reply":"fixed","text":"The floor past the edge has data-covered=\"no\"; its sides go on solid like those of the other passages.","changed":["floor-13"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r0\n\nFirst round: no feedback and no findings to answer.","""round r1

## Findings of this round
- F002, fixed: the two pits are marked as pits and the floor is taken out inside.
- F001, fixed: the two humps beside the breaks in the ring are gone. The ring's ends and the shaft's line are unchanged.
- F003, fixed: the west passage has solid sides like the others.""")
r=r.replace("The two humps there are drawn pale, as nobody reaches them.","The two humps there are left out, as nobody reaches them.")
r=r.replace("- The two hollows in the chambers are ledges with floor inside.","- The two pits in the chambers are filled.")
r=re.sub(r"- The hollows as ledges.*?\n","- The data has an unseen floor over each pit, at -1.9 yalms, that people can stand on. It leads nowhere, so the pits are filled all the same.\n",r)
r=re.sub(r"- The west passage \(to.*?\n","",r)
open('out/report.md','w').write(r)
