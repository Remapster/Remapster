import math
p='out/decor.svg'; s=open(p).read()
L=[]
L.append('<path id="altar-plinth" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1045,425 L1091,425 L1091,468 L1086,479 L1084,492 Q1080,507 1068,507 Q1056,507 1052,492 L1050,479 L1045,468Z"/>')
L.append('<path id="altar-tablet" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1052,470 L1052,445 Q1052,431 1068,431 Q1084,431 1084,445 L1084,470Z"/>')
L.append('<circle id="altar-disc" data-layer="landmarks" class="rm-s-detail" cx="1068" cy="487" r="7"/>')
# outer-end centre, inner end (west side); mirrored about x=1068
slabs=[((1026,459),(1033,469)),((1011,472),(1021,481)),((999,490),(1011,495)),((993,511),(1004,512))]
r=6
for i,(a,b) in enumerate(slabs,1):
  dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy);dx/=l;dy/=l;nx,ny=-dy,dx
  for side in('west','east'):
    f=lambda x,y:'%d,%d'%(round(x if side=='west' else 2136-x),round(y))
    q=[f(b[0]+nx*r,b[1]+ny*r),f(a[0]+nx*r,a[1]+ny*r),f(a[0]-nx*r,a[1]-ny*r),f(b[0]-nx*r,b[1]-ny*r)]
    sw=1 if side=='west' else 0
    L.append(f'<path id="slab-{side}-{i}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="M{q[0]} L{q[1]} A{r},{r} 0 0 {sw} {q[2]} L{q[3]}Z"/>')
k=.45;X,Y=973,1085
arrow=f'<use id="climb-hole-rim" data-layer="decorations" href="#rm-two-way" x="{X-56*k:.1f}" y="{Y-20*k:.1f}" width="{112*k:.1f}" height="{40*k:.1f}"/>'
s=s.replace('data-name="Hall">\n','data-name="Hall">\n'+'\n'.join(L)+'\n').replace('data-name="Corridor">\n','data-name="Corridor">\n'+arrow+'\n')
open(p,'w').write(s)
