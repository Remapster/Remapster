from fit import *
def cand(xs,ys,angs,edge):
  R=[]
  for x in xs:
    for y in ys:
      for a in angs:
        s,h=both(x,y,a)
        hit=[n for n,l in W.items() if l.intersects(s)]
        if hit!=[edge] or W[edge].intersection(s).geom_type!='Point': continue
        if h.intersects(pools): continue
        hd=min(l.distance(h) for l in W.values()); td=min(l.distance(Point(s.coords[0])) for l in W.values())
        q=W[edge].intersection(s); al=s.project(q)   # 36ish is the anchor
        sd=min(l.distance(s) for n,l in W.items() if n!=edge)
        if hd<2 or td<3 or not 24<al<62: continue
        R.append((min(hd,td,sd+1),x,y,a,round(hd,1),round(td,1),round(al),s.union(h)))
  return R
w=cand(range(784,815),range(1088,1116,2),range(250,315,5),'wall-33')
n=cand(range(826,870,2),range(1030,1078,2),range(120,300,5),'wall-34')+cand(range(840,884,2),range(1050,1084,2),range(20,180,5),'wall-35')
print(len(w),len(n))
best=[]
for a in w:
  for b in n:
    d=a[7].distance(b[7])
    if d>=4: best.append((min(a[0],b[0],d*.7),round(d,1),a[1:7],b[1:7]))
for b in sorted(best,key=lambda b:-b[0])[:12]: print(b)
print('n alone');[print(b[:7]) for b in sorted(n,key=lambda b:-b[0])[:12]]
print('35');[print(b[:7]) for b in sorted([b for b in n if 0<b[3]<120],key=lambda b:-b[0])[:8]]
print('pairs west over 34')
E1=unary_union(both(910,1118,185))
best=[]
for a in w:
  for b in n:
    if b[7].distance(E1)<3: continue
    d=a[7].distance(b[7])
    if d>0: best.append((min(a[0],b[0],d*.8),round(d,1),a[1:7],b[1:7]))
for b in sorted(best,key=lambda b:-b[0])[:12]: print(b)
print('35 clear of the east arrow',[b[:7] for b in n if b[7].distance(E1)>=3 and b[1]>0 and b[3]<120])
