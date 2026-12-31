import re,math
d=open('drawing.svg').read()
W=[];L={}
for i,p in re.findall(r'<path id="((?:wall|ledge)-[^"]+)"[^>]* d="([^"]+)"',d):
    q=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p)]
    if p.strip().endswith('Z'): q.append(q[0])
    s=list(zip(q,q[1:]))
    if i.startswith('ledge'): L[i]=s
    else: W+=s
def dist(p,s):
    (ax,ay),(bx,by)=s;dx,dy=bx-ax,by-ay;t=max(0,min(1,((p[0]-ax)*dx+(p[1]-ay)*dy)/(dx*dx+dy*dy or 1)))
    return math.hypot(p[0]-ax-t*dx,p[1]-ay-t*dy)
def cr(a,b,c,e):
    f=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    return f(a,b,c)*f(a,b,e)<0 and f(c,e,a)*f(c,e,b)<0
top=[(27.7,19.6),(40.6,19.2),(53.5,19.6),(57,20)]; bot=[(56,24.2),(47.1,23.1),(34.2,22.3),(27.7,22.2)]
head=[(54,11.4),(78,25.9),(50.5,32.4),(57,21.4),(54,11.4)]
def place(X,Y,K,A,m):
    c,s=math.cos(math.radians(A)),math.sin(math.radians(A))
    T=lambda p:(X+K*((p[0]-44)*c-m*(p[1]-21)*s),Y+K*((p[0]-44)*s+m*(p[1]-21)*c))
    return [T(p) for p in top+bot+top[:1]],[T(p) for p in head]
def clear(X,Y,K,A,m,S):
    t,h=place(X,Y,K,A,m); best=99
    for poly in (t,h):
        for a,b in zip(poly,poly[1:]):
            for s in S:
                if cr(a,b,*s): return -1
                best=min(best,dist(a,s),dist(b,s),dist(s[0],(a,b)),dist(s[1],(a,b)))
    return best-1.5
if __name__=='__main__':
  for n,l,Ks,A0 in [('G-6','ledge-5',(.35,.3),(-110,30)),('G-9','ledge-6',(.45,.4,.35,.3),(20,130)),('H-9','ledge-7',(.45,.4,.35,.3),(-20,90))]:
    S=[s for s in W if min(math.dist(s[0],L[l][0][0]),math.dist(s[1],L[l][0][0]))<70]
    for K in Ks:
      for m in (1,-1):
        r=[]
        for a,b in L[l]:
          for i in range(0,11):
            X=a[0]+(b[0]-a[0])*i/10;Y=a[1]+(b[1]-a[1])*i/10
            for A in range(*A0,3):
              for sh in (0,-2,-4,2):
                c,s=math.cos(math.radians(A)),math.sin(math.radians(A))
                x,y=X+sh*c,Y+sh*s
                t,h=place(x,y,K,A,m)
                r.append((round(clear(x,y,K,A,m,S),2),round(min(dist(p,q) for p in h for q in L[l]),1),round(x,1),round(y,1),A,sh))
        r.sort(reverse=True);print(n,K,m,r[:4])
