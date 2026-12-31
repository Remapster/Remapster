import re,sys
from shapely.geometry import Polygon,Point
d=open('drawing.svg').read(); b=open('brief.md').read()
sec=b[b.index('## Hollows with water'):b.index('## Not floor')]
hol=[(float(x),float(y),int(a)) for x,y,a in re.findall(r'\| \((\d+), (\d+)\) \| (\d+) \|',sec)]
wt=b[b.index('## Water'):b.index('## Hollows')]
wat=[tuple(map(int,m)) for m in re.findall(r'\((\d+), (\d+)\) to \((\d+), (\d+)\)',wt)]
def pts(p): return [tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',p)]
out={};used=set();usedw=set()
for g in ['east','north-east','north-west','west','room-526','south']:
    i=d.index(f'<g id="{g}"');s=d[i:d.index('</g>',i)]
    n=0
    for w,p in re.findall(r'<path id="(wall-\d+)"[^>]*? d="([^"]*Z)"',s):
        P=Polygon(pts(p)); h=[k for k,(x,y,a) in enumerate(hol) if P.distance(Point(x,y))<1]
        c=[k for k,(x0,y0,x1,y1) in enumerate(wat) if P.intersects(Polygon([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]))]
        ww=[k for k in c if abs(P.bounds[0]-wat[k][0])<8]
        ok=bool(h) or P.area<120
        print(g,w,'area',round(P.area),'yalm2',round(P.area*1.5625),'hollows',[hol[k] for k in h],'bbox',P.bounds,P.is_valid)
        if g!='x': n+=1; out[f'pond-{g}-{n}']=(g,w,p,bool(h))
        used|=set(h)
print(len(out),'hollows not covered',[hol[k] for k in range(len(hol)) if k not in used])
s=open('out/decor.svg').read()
cnt={}
add={}
for k,(g,w,p,h) in out.items():
    if w in('wall-389','wall-413'): continue
    cnt[g]=cnt.get(g,0)+1
    i=f'pond-{g}-{cnt[g]}'
    line=f'<path id="{i}" data-layer="water" class="rm-f-pond" d="{p}"/>'
    if f'id="{i}"' in s: assert line in s,i; continue
    add.setdefault(g,[]).append(line); 
import json
ids=[re.search('id="([^"]+)',l)[1] for v in add.values() for l in v]
F=[f for f in json.load(open('findings.json'))['findings'] if f['id']=='F002'][0]['ids']
print('new',len(ids),'same ids as the finding',set(ids)==set(F),cnt)
if '--write' in sys.argv:
    for g,ls in add.items():
        if g=='room-526':
            for l in ls:
                nxt={'1':'2','3':'4'}[re.search(r'-(\d)"',l)[1]]
                s=s.replace(f'<path id="pond-room-526-{nxt}"',l+'\n'+f'<path id="pond-room-526-{nxt}"')
        else:
            s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(ls)+'\n',s,count=1)
    open('out/decor.svg','w').write(s)
