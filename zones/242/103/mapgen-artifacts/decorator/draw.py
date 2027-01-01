import math,re
CX,CY=1024,1228
D=open('drawing.svg').read()
P=dict(re.findall(r'<path id="([^"]+)"[^>]*? d="([^"]+)"',D))
def pt(a,r): return CX+r*math.sin(math.radians(a)),CY-r*math.cos(math.radians(a))
def fm(p): return '%d,%d'%(round(p[0]),round(p[1]))
def segs(ids):
    for i in ids:
        for sub in P[i].split('M')[1:]:
            q=[tuple(map(float,s.split(','))) for s in re.findall(r'[-\d.]+,[-\d.]+',sub)]
            if 'Z' in sub:q.append(q[0])
            yield from zip(q,q[1:])
def hits(a,ids):
    dx,dy=math.sin(math.radians(a)),-math.cos(math.radians(a));o=[]
    for (x1,y1),(x2,y2) in segs(ids):
        ex,ey=x2-x1,y2-y1;den=dx*ey-dy*ex
        if abs(den)<1e-9: continue
        r=((x1-CX)*ey-(y1-CY)*ex)/den;t=((x1-CX)*dy-(y1-CY)*dx)/den
        if r>0 and -.001<=t<=1.001:o.append(r)
    return o
o=[]
def add(id,layer,cls,tag): o.append(f'<{tag.split(" ",1)[0]} id="{id}" data-layer="{layer}" class="{cls}" {tag.split(" ",1)[1]}/>')
for i in range(1,7): add(f'pond-{i}','water','rm-f-pond',f'path d="{P["wall-%d"%i]}"')
inner=['wall-%d'%i for i in range(1,7)]+['wall-t2088a','wall-t347c8','wall-tb01b3']
def flight(id,angs):
    d=[]
    for a in angs:
        r1=max([r for r in hits(a,inner) if 335<r<365] or [351])+2
        r2=max(hits(a,['wall-te8763']))-2
        d.append('M%s L%s'%tuple('%.1f,%.1f'%pt(a,r) for r in (r1,r2)))
    add(id,'stairs','rm-s-stair','path d="'+' '.join(d)+'"')
flight('stairs-west',[-2.25*k for k in range(60)])
flight('stairs-east',[90+2.25*k for k in range(20)])
# stone half domes at the bridge ends
for n,d in (('north-west','M796,962 L798,970 L798,984 L792,996 L780,1002 L766,1002 L758,999 L775,979 Z'),
 ('west','M674,1202 L682,1206 L692,1215 L696,1228 L692,1241 L682,1250 L674,1254 L672,1228 Z'),
 ('south-west','M758,1457 L766,1454 L780,1454 L792,1460 L798,1472 L798,1486 L796,1494 L775,1477 Z'),
 ('south','M998,1578 L1002,1570 L1011,1560 L1024,1556 L1037,1560 L1046,1570 L1050,1578 L1024,1580 Z')):
    q=[tuple(map(float,w.split(','))) for w in re.findall(r'\d+,\d+',d)]
    A=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]));sg=1 if A>0 else -1
    # each side moved 1.4 px inwards, so the thin wall keeps its width
    L=[]
    for a,b in zip(q,q[1:]+q[:1]):
        ex,ey=b[0]-a[0],b[1]-a[1];l=math.hypot(ex,ey);nx,ny=-ey/l*sg,ex/l*sg
        L.append((a[0]+1.4*nx,a[1]+1.4*ny,ex,ey))
    w=[]
    for (x1,y1,ax,ay),(x2,y2,bx,by) in zip(L[-1:]+L[:-1],L):
        den=ax*by-ay*bx
        t=((x2-x1)*by-(y2-y1)*bx)/den if abs(den)>1 else 0
        w.append('%.1f,%.1f'%((x1+ax*t,y1+ay*t) if abs(den)>1 else (x2,y2)))
    d='M'+' L'.join(w)+' Z'
    add('half-dome-'+n,'landmarks','rm-f-paper',f'path d="{d}"')
# woven floor: panels between eight stone bands
def panel(r1,r2,k,h=8):
    a=45*k;f=lambda r:math.degrees(math.asin(h/r))
    return 'M%s A%d,%d 0 0 1 %s L%s A%d,%d 0 0 0 %s Z'%(fm(pt(a+f(r2),r2)),r2,r2,fm(pt(a+45-f(r2),r2)),fm(pt(a+45-f(r1),r1)),r1,r1,fm(pt(a+f(r1),r1)))
add('mats-outer','decorations','rm-s-detail','path d="'+' '.join(panel(100,138,k) for k in range(8))+'"')
add('mats-inner','decorations','rm-s-detail','path d="'+' '.join(panel(42,87,k) for k in range(8))+'"')
for i,(x,y) in enumerate([(970,1174),(1078,1174),(970,1282),(1078,1282),(1206,1014)],1):
    add(f'table-{i}','decorations','rm-f-paper rm-s-decoration',f'circle cx="{x}" cy="{y}" r="19"')
add('pedestal','landmarks','rm-f-paper rm-s-building',f'circle cx="{CX}" cy="{CY}" r="18"')
add('pedestal-urn','landmarks','rm-f-paper rm-s-detail',f'circle cx="{CX}" cy="{CY}" r="9"')
beds=[[(1240,835),(1270,855),(1241,898),(1212,879)],[(1298,876),(1326,898),(1293,938),(1266,916)],[(1354,926),(1375,952),(1335,984),(1313,957)]]
for i,q in enumerate(beds,1):
    add(f'bed-{i}','decorations','rm-f-paper rm-s-decoration','path d="M'+' L'.join(map(fm,q))+' Z"')
    m=lambda a,b:(a[0]+.27*(b[0]-a[0]),a[1]+.27*(b[1]-a[1]))
    add(f'bed-{i}-pillow','decorations','rm-s-detail',f'path d="M{fm(m(q[0],q[3]))} L{fm(m(q[1],q[2]))}"')
for i,(x,y) in enumerate([(823,1143),(941,1429),(1223,1315)],1):
    add(f'lamp-{i}','decorations','rm-f-paper rm-s-decoration',f'circle cx="{x}" cy="{y}" r="5"')
s=open('out/decor.svg').read()
s=re.sub(r'(<g id="heavens-tower"[^>]*>).*?</g>',lambda m:m[1]+'\n'+'\n'.join(o)+'\n</g>',s,flags=re.S)
open('out/decor.svg','w').write(s)
