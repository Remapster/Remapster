# Lava as pits: the closed parts, and the rocks standing in them
import sys,io,contextlib
sys.path.insert(0,'scratch')
with contextlib.redirect_stdout(io.StringIO()):
    from build import *
def clean(g):
    g=max(polys(g.buffer(.2).buffer(-.2)),key=lambda p:p.area); return max(polys(rnd(Polygon(g.exterior).simplify(.6))),key=lambda p:p.area)
PIT={}
for n,p in(('chasm-east-1',(1335,600)),('chasm-east-2',(1340,703)),('chasm-east-3',(1337,848))): PIT[n]=clean(at(fE,[p]))
for n,p in(('chasm-west-1',(1158,975)),('chasm-west-2',(1156,1093)),('chasm-west-3',(1159,1175))): PIT[n]=clean(at(fW,[p]))
for a,dx,dy in(('great-hall-north',0,0),('great-hall-east',512,384)):
    f=faces(translate(hall,dx,dy),[l for n,l in led if n==a])
    for k,p in((1,(1018,512)),(2,(1020,585))): PIT[f'{a}-{k}']=clean(at(f,[(p[0]+dx,p[1]+dy)]))
i=0
for a,l in led:
    if a is None: i+=1; PIT[f'pool-{i}']=Polygon(l.coords)
R0=load=None
R0=H['rock']
rocks={}
for n,g in PIT.items():
    x0,y0,x1,y1=[int(v) for v in g.bounds]; s=px(x0-2,y0-2,x1+2,y1+2); m=R0[s]
    m=nd.binary_closing(m,iterations=1)
    m=nd.binary_opening(m,iterations=2)
    q=translate(topoly(m),x0-2,y0-2) if m.any() else Polygon()
    q=q.intersection(g.buffer(-3)); out_=[]
    for p in polys(q.buffer(-.8).buffer(.8)):
        if p.area<9: continue
        p=Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>45]).simplify(.8 if p.area>60 else .4)
        for z in polys(rnd(p)):
            if z.area>8: out_.append(z)
    rocks[n]=out_
if __name__=='__main__':
    for n in PIT: print(n,round(PIT[n].area),len(PIT[n].exterior.coords),[(round(r.centroid.x),round(r.centroid.y),round(r.area),len(r.interiors)) for r in rocks[n]])
