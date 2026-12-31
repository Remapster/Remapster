from fit2 import *
for n,l,A0 in [('north','ledge-2',(112,150)),('west','ledge-1',(112,164)),('south','ledge-3',(196,240))]:
    c0=L[l][len(L[l])//2][0]
    S=[s for s in W if min(math.dist(s[0],c0),math.dist(s[1],c0))<90]
    for K in (.8,.7,.65,.6,.55,.5):
        r=[]
        for m in (1,-1):
          for a,b in L[l]:
            for i in range(0,10,2):
              X=a[0]+(b[0]-a[0])*i/10;Y=a[1]+(b[1]-a[1])*i/10
              for A in range(*A0,4):
                co,si=math.cos(math.radians(A)),math.sin(math.radians(A))
                for sh in (0,2,4):
                  x,y=X+sh*co,Y+sh*si
                  t,h=place(x,y,K,A,m)
                  # shaft crosses the lip once
                  if sum(cr(t[0],t[3],*q) for q in L[l])!=1: continue
                  if any(cr(p,q,*s) for p,q in zip(h,h[1:]) for s in L[l]): continue
                  c=clear(x,y,K,A,m,S)
                  hl=min(dist(p,q) for p in h for q in L[l])-1.5
                  r.append((round(min(c,hl),2),round(c,2),round(hl,1),round(x,1),round(y,1),A,m))
        r.sort(reverse=True);print(n,K,r[:3])
