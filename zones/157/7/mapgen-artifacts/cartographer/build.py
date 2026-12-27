CUB=1
import re
W='rm-s-wall_built';F='rm-f-floor_built'
B=lambda x,y:f'A54,54 0 0 1 {x},{y}'
wall=' '.join(['M888,840',B(912,876),B(956,905),'H975',B(1011,876),'V820','A54,54 0 1 1 1037,820','V876',B(1073,905),'H1092',B(1136,876),B(1160,840),
'A57,57 0 1 1 1273,832','V848',B(1273,944),'V976',B(1273,1072),'V1104',B(1273,1200),'V1216','A57,57 0 0 1 1216,1273','H1200',B(1104,1273),'H1072',B(976,1273),'H944',B(848,1273),'H832','A57,57 0 0 1 775,1216','V1200',B(775,1104),'V1072',B(775,976),'V944',B(777,847)])
pts=[(975,975),(1008,965),(1040,965),(1073,975),(1083,1008),(1083,1040),(1073,1073),(1040,1083),(1008,1083),(975,1073),(965,1040),(965,1008)]
P=lambda q:'M'+' L'.join(f'{x},{y}' for x,y in q)+' Z'
pil='M974,974 C1007,962 1041,962 1074,974 C1086,1007 1086,1041 1074,1074 C1041,1086 1007,1086 974,1074 C962,1041 962,1007 974,974 Z'
rev='M974,974 C962,1007 962,1041 974,1074 C1007,1086 1041,1086 1074,1074 C1086,1041 1086,1007 1074,974 C1041,962 1007,962 974,974 Z'
floor=wall+' A57,57 0 0 1 777,817 L814,825 A19,19 0 1 1 832,851 V889 A57,57 0 0 0 888,840 Z '+rev
def p(i,c,l,d,x=''): return f'<path id="{i}" class="{c}" data-layer="{l}"{x} d="{d}"/>'
plats={'north':'M1018,764 L1029,753 A16,16 0 1 1 1039,763 L1028,774','north-east':'M1210,828 L1221,817 A16,16 0 1 1 1231,827 L1220,838',
'south-west':'M838,1220 L827,1231 A16,16 0 1 1 817,1221 L828,1210','south-east':'M1210,1220 L1221,1231 A16,16 0 1 0 1231,1221 L1220,1210'}
g=['<g id="hall" data-name="Hall">',p('floor-1',F,'floor-L0',floor),p('wall-t5a2aa',W,'walls',wall),p('wall-tb7395',W,'walls',pil),'</g>',
'<g id="spiral-stairs" data-name="Spiral stairs">',
p('floor-2',F,'floor-L1','M832,851 A19,19 0 1 0 813,832 H775 A57,57 0 1 1 832,889 Z'),
p('ledge-5',W,'walls','M775,832 H813'),
p('wall-t57898',W,'walls','M777,847 A57,57 0 0 1 775,832 A57,57 0 1 1 832,889'),
p('wall-tb4951',W,'walls','M813,832 A19,19 0 1 1 832,851'),
'</g>','<g id="warp-platforms" data-name="Warp platforms">']
for n,(k,d) in enumerate(plats.items()):
  g+=[p(f'floor-{n+4}',F,'floor-L1',d+' Z'),p(f'ledge-{n+1}',W,'walls',d)]
g.append('</g>')
import math
def cub(d):
  t=re.findall(r'[MLHVACZ]|-?[\d.]+',d);o=[];i=0;x=y=0
  while i<len(t):
    c=t[i];i+=1
    if c=='Z': o.append('Z');continue
    if c in 'ML': x,y=int(t[i]),int(t[i+1]);i+=2;o.append(f'{c}{x},{y}')
    elif c=='C':
      q=[]
      while i<len(t) and t[i][-1].isdigit(): q.append(t[i]);i+=1
      x,y=int(q[-2]),int(q[-1]);o.append('C'+' '.join(f'{q[j]},{q[j+1]}' for j in range(0,len(q),2)))
    elif c=='H': x=int(t[i]);i+=1;o.append(f'H{x}')
    elif c=='V': y=int(t[i]);i+=1;o.append(f'V{y}')
    else:
      r,_,_,la,sw,X,Y=map(int,t[i:i+7]);i+=7
      if r<20: o.append(f'A{r},{r} 0 {la} {sw} {X},{Y}');x,y=X,Y;continue
      dx,dy=X-x,Y-y;L=math.hypot(dx,dy);h=math.sqrt(max(0,r*r-L*L/4))
      s_=1 if la!=sw else -1
      # centre
      cx=(x+X)/2-s_*h*dy/L;cy=(y+Y)/2+s_*h*dx/L
      a=math.atan2(y-cy,x-cx);b=math.atan2(Y-cy,X-cx);w=b-a
      if sw and w<0:w+=2*math.pi
      if not sw and w>0:w-=2*math.pi
      n=max(1,math.ceil(abs(w)/1.1));k=4/3*math.tan(w/n/4)
      f=lambda v:round(v)
      for j in range(n):
        p0=a+w*j/n;p1=a+w*(j+1)/n
        A=(cx+r*(math.cos(p0)-k*math.sin(p0)),cy+r*(math.sin(p0)+k*math.cos(p0)))
        B=(cx+r*(math.cos(p1)+k*math.sin(p1)),cy+r*(math.sin(p1)-k*math.cos(p1)))
        E=(X,Y) if j==n-1 else (f(cx+r*math.cos(p1)),f(cy+r*math.sin(p1)))
        o.append(f'C{f(A[0])},{f(A[1])} {f(B[0])},{f(B[1])} {E[0]},{E[1]}')
      x,y=X,Y
  return ' '.join(o)
g=[re.sub(r' d="([^"]*)"',lambda m:' d="'+cub(m[1])+'"',q) if CUB else q for q in g]
s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n'+'\n'.join(g)+'\n</svg>\n'
open('out/drawing.svg','w').write(s)
