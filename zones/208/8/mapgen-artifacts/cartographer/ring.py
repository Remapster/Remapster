import json,math
D=json.load(open('scratch/h.json'));Z={}
o=next(iter(D.values()));print(list(o), [k for k in o if k not in('u','v')])
for o in D.values():
  g=next(v for k,v in o.items() if k in('trims','heights','values','rows','grid','layers'))
  g=g if isinstance(g,list) else next(iter(g.values()))
  if isinstance(g,dict): g=next(v for v in g.values() if isinstance(v,list))
  if isinstance(g[0],dict): g=next(v for v in g[0].values() if isinstance(v,list))
  for j,v in enumerate(o['v']):
    for i,u in enumerate(o['u']): Z[int(u),int(v)]=g[j][i]
def h(x,y):
  a,b=math.floor(x),math.floor(y);f,g=x-a,y-b
  q=[Z.get(k) for k in((a,b),(a+1,b),(a,b+1),(a+1,b+1))]
  if None in q:return None
  return (q[0]*(1-f)+q[1]*f)*(1-g)+(q[2]*(1-f)+q[3]*f)*g
for t in range(0,360,10):
  c,s=math.sin(math.radians(t)),-math.cos(math.radians(t));p=[]
  for r in range(20,60):
    z=h(906+c*r,886+s*r)
    if z is None:break
    p.append((r,z))
  # steep runs over 4px window
  st=[(r,math.degrees(math.atan((p[i+4][1]-p[i][1])*3.2/4))) for i,(r,z) in enumerate(p[:-4])]
  hi=[r+2 for r,a in st if a>50]
  m=max(st,key=lambda q:q[1])
  # end of the main rise: outermost r of first steep run
  print(t,'max %d deg at r=%d'%(m[1],m[0]+2),'steep r',hi,'at',(round(906+c*(m[0]+2)),round(886+s*(m[0]+2))),'h end %.1f r%d'%(p[-1][1],p[-1][0]))
