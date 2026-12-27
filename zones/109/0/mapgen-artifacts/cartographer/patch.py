s=open('scratch/draw.py').read()
s=s.replace("LEVEL, TOL, R = -23.3, 1.0, 2.0","LEVEL, TOL, R = -23.3, 1.4, 2.0")
s=s.replace("g=M.mask_polygon(m,k,o).buffer(R).buffer(-2*R).buffer(R)\nbig=","""big=""")
s=s.replace("g=big(g)\ng=Polygon(","""raw=big(M.mask_polygon(m,k,o))
mounds=[Polygon(h).buffer(-.6).buffer(.6) for h in raw.interiors if 30<=Polygon(h).area<=1000]
raw=Polygon(raw.exterior,[h for h in raw.interiors if Polygon(h).area>1000])
g=big(raw.buffer(R).buffer(-2*R).buffer(R))
g=Polygon(""",1)
s=s.replace("Fr=[ring(F","""tr=[]
for t in re.findall(r'<path [^>]*>',open('walls.svg').read()):
    q=[tuple(map(float,x)) for x in re.findall(r'(-?[\\d.]+),(-?[\\d.]+)',re.search(r' d="([^"]*)"',t)[1])]
    if len(q)>1: tr.append((re.search(r'id="([^"]*)"',t)[1],LineString(q)))
site=box(1390,715,1420,742); W2=[]; used=set()
for q in mounds:
    q=big(q)
    if q.intersects(site) or q.area<30: continue
    c=[(i,l) for i,l in tr if q.buffer(1.5).covers(l) and i not in used and i!='wall-t77994']
    i=max(c,key=lambda x:x[1].length)[0] if c else None
    if i: used.add(i)
    p=ring(q.simplify(.8).exterior.coords); W2.append((i,p)); 
    if not P.contains(Polygon(p)): print('mound over wall',q.bounds)
    F=F.difference(Polygon(p))
hut=[(1408,721),(1415,729),(1405,738),(1398,730)]
F=big(F.difference(Polygon(hut)))
print('mounds',len(W2),'with traced id',len(used))
Fr=[ring(F""",1)
s=s.replace("out+=['</g>','<g id=\"outpost\"","""for j,(i,p) in enumerate(W2,len(walls)+1): out.append(f'<path id="{i or "wall-%d"%j}" data-layer="walls" class="rm-s-wall" d="{d(p)}"/>')
out+=['</g>','<g id=\"outpost\"""")
s=s.replace('d="M1408,721 L1415,728 L1404,737 L1397,730 Z"/>\'','d="\'+d(hut)+\'"/>\'')
open('scratch/draw.py','w').write(s)
