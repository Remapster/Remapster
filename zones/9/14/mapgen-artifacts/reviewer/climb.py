import json
from heapq import *
d=json.load(open('scratch/g.json'));L=d['layers']
k=L[0] if isinstance(L,list) else L[list(L)[0]]
R=k if isinstance(k,list) else [v for v in k.values() if isinstance(v,list) and isinstance(v[0],list)][0]
U,V=d['u'],d['v'];print(len(R),len(R[0]))
H={(int(u),int(v)):R[j][i] for j,v in enumerate(V) for i,u in enumerate(U) if R[j][i] is not None and v<=1164}
def run(H,src,dst,down,cost):
  q=[(0,s,(0,0)) for s in src if s in H];P={}
  while q:
    c,p,f=heappop(q)
    if p in P: continue
    P[p]=f
    if dst(p):
      t=[];x=p
      while x!=(0,0): t.append((x,round(H[x],1)));x=P[x]
      return round(c,2),t[::-1]
    for a in(-1,0,1):
      for b in(-1,0,1):
        n=(p[0]+a,p[1]+b)
        if n in H and n not in P and (a or b):
          e=H[n]-H[p]; e=e if e>0 else (0 if down else -e)
          heappush(q,(max(c,e),n,p))
# body of radius r: footprint keeps its highest ground
def body(H,r):
  o=[(a,b) for a in range(-r,r+1) for b in range(-r,r+1) if a*a+b*b<=r*r]
  return {p:max(H.get((p[0]+a,p[1]+b),-99) for a,b in o) for p in H}
W=[(1186,v) for v in range(1142,1158)]; E=[(1230,v) for v in range(1144,1162)]
for r in(0,1,2):
  B=body(H,r)
  for n,s,t in(('W>E',W,lambda p:p[0]==1230),('E>W',E,lambda p:p[0]==1186)):
    for dn in(1,0):
      x=run(B,s,t,dn,0);print('radius',r,n,'free drop' if dn else 'both','worst step',x and x[0]); 
      if x and r==1: print('   ',x[1][::2])
