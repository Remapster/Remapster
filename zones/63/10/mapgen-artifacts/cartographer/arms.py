s=open("out/drawing.svg").read()
R=lambda t:[tuple(map(int,p.split(","))) for p in t.split()]
# wall-3's frame: points of each arm's end, before and after
edits=[(R("999,979 989,983 988,988 993,989 997,986 1004,985"),R("999,979 993,981 992,986 997,986 1004,985")),
       (R("990,1000 995,999 996,995 994,992 989,992 981,998"),R("990,1000 992,999 994,995 992,993 988,993 981,998"))]
T={3:(0,0,0),4:(1,2048,0),8:(2,1983,2048),9:(3,64,2047),11:(1,2112,65)}
def f(p,t):
  r,dx,dy=t;x,y=p
  u,v=[(x,y),(-y,x),(-x,-y),(y,-x)][r]
  return "%d,%d"%(u+dx,v+dy)
for i,t in T.items():
  for a,b in edits:
    A=" L".join(f(p,t) for p in a);B=" L".join(f(p,t) for p in b)
    assert s.count(A)==2,(i,A,s.count(A))   # the wall and the floor's hole
    s=s.replace(A,B)
open("out/drawing.svg","w").write(s)
