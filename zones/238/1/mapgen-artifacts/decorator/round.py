# F016: the five huts as two straight sides and two true half circles, on the old centre line;
# length and width grow only until the floor under them (old polygon) stays within 0.6 px, under the line
import re,math
S=open('out/decor.svg').read(); D=open('drawing.svg').read()
H={'guild.west':(65.9,566.3,1097.9,64.1,41.2,9),'guild.east':(67.4,625.2,1073.4,64.6,41.2,10),
   'tavern':(22,759.3,1228.3,104,44.1,14),'hostelry':(22,721,1320.5,103.6,43.5,15),'catalyst-shop':(0,1019.5,1093.5,73,47,4)}
for i,(a,x,y,L,W,f) in H.items():
    c,n=math.cos(math.radians(a)),math.sin(math.radians(a))
    P=[tuple(map(float,p)) for p in re.findall(r'([\d.]+),([\d.]+)',re.search(r'id="floor-%d"[^>]* d="([^"]+)"'%f,D)[1])]
    U=[((p-x)*c+(q-y)*n,-(p-x)*n+(q-y)*c) for p,q in P]
    best=min((dl+2*dw+abs(o)*.1,dl,dw,o) for dl in [k*.2 for k in range(21)] for dw in [k*.2 for k in range(11)] for o in (0,.3,-.3)
      if max(math.hypot(max(0,abs(u-o)-(L+dl-W-dw)/2),v)-(W+dw)/2 for u,v in U)<=.6)
    _,dl,dw,o=best; L+=dl;W+=dw;h=(L-W)/2;r=W/2
    g=lambda u,v:'%.1f,%.1f'%(x+(u+o)*c-v*n,y+(u+o)*n+v*c)
    d='M%s L%s A%.2f,%.2f 0 0 1 %s L%s A%.2f,%.2f 0 0 1 %s Z'%(g(-h,-r),g(h,-r),r,r,g(h,r),g(-h,r),r,r,g(-h,-r))
    S,k=re.subn(r'(<path id="%s"[^>]* d=")[^"]+'%re.escape(i),lambda m:m[1]+d,S); assert k==1; print(i,'grew %.1f x %.1f'%(dl,dw),d)
open('out/decor.svg','w').write(S)
