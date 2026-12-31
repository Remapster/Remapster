import re,math
s=open('drawing.svg').read()
L={}
for i,d in re.findall(r'<path id="((?:wall|ledge)-\d+)"[^>]* d="([^"]+)"',s):
    p=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
    if 'Z' in d:p.append(p[0])
    L[i]=[(a,b) for a,b in zip(p,p[1:]) if min(math.dist(a,(1055,927)),math.dist(b,(1055,927)))<140]
def ds(p,a,b):
    vx,vy=b[0]-a[0],b[1]-a[1];n=vx*vx+vy*vy
    t=0 if n==0 else max(0,min(1,((p[0]-a[0])*vx+(p[1]-a[1])*vy)/n))
    return math.dist(p,(a[0]+t*vx,a[1]+t*vy))
def dense(p):
    o=[]
    for a,b in zip(p,p[1:]+p[:1]):
        o+=[(a[0]+(b[0]-a[0])*t/8,a[1]+(b[1]-a[1])*t/8) for t in range(8)]
    return o
head=dense([(78,25.9),(54,11.4),(57,21.4),(50.5,32.4)])
shaft=dense([(27.7,19.6),(40.6,19.2),(60,20.1),(60,24.7),(40.6,22.6),(27.7,22.2)])
tail=[(27.7,19.6),(27.7,22.2)]
def ev(X,Y,A,K,led):
    c,q=math.cos(math.radians(A)),math.sin(math.radians(A))
    T=lambda P:[(X+K*((x-44)*c-(y-21)*q),Y+K*((x-44)*q+(y-21)*c)) for x,y in P]
    f=lambda P,ids:min(ds(p,a,b) for p in P for i in ids for a,b in L[i])-1.5
    w=[i for i in L if not i.startswith('ledge')]
    return f(T(head),[led]),f(T(tail),[led]),f(T(head),w),f(T(shaft),w)
for n,led,X0,Y0,As in(('west','ledge-1',992,927,range(15,91,5)),('east','ledge-2',1118,925,range(90,176,5))):
  for K in(.5,.55,.6):
    print(n,K)
    print(' remark spot',[(A,*[round(v,1) for v in ev(X0,Y0,A,K,led)]) for A in As if ev(X0,Y0,A,K,led)[2]>0])
    r=[]
    for A in As:
      for dx in range(-8,9):
        for dy in range(-8,9):
          X,Y=X0+dx/2,Y0+dy/2
          if min(ds((X,Y),a,b) for a,b in L[led])>1.6: continue
          e=ev(X,Y,A,K,led); r.append((round(min(e),2),X,Y,A,[round(v,1) for v in e]))
    for x in sorted(r,reverse=True)[:4]:print('  ',x)
