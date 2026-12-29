import sys; sys.path.insert(0,'scratch')
from ways import *
import plot, json
from shapely.geometry import box
W0=poly(C['ways-west'][1]); E0=poly(C['ways-east'][1])
tor=unary_union([poly(v[1]) for k,v in D.items() if k.startswith('floor-') and v[0]=='parradamo-tor'])
def make(fk):
    fl=poly(D[fk][1]); g=recipe(fl,.05)
    if fk=='floor-200': g=g.difference(tor)
    # nothing in the Tor's hull: the wall-adjacent extension is only at maze walls
    g=g.buffer(-.1).buffer(.1).simplify(.06)
    return unary_union([p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>.5])
if __name__=='__main__':
    for n,fk,o in (('ways-west','floor-100',W0),('ways-east','floor-200',E0)):
        g=make(fk); fl=poly(D[fk][1])
        print(n,g.area,'old',o.area,'floor',fl.area,'pieces',len(getattr(g,'geoms',[g])),'uncovered floor',round(fl.difference(walls).difference(g).area,1),'over hill inside',round(g.difference(fl).difference(walls).area,1))
        for p in sorted(getattr(fl.difference(walls).difference(g),'geoms',[]),key=lambda p:-p.area)[:6]: print('  un',[round(x,1) for x in p.bounds],round(p.area,2))
        open(f'scratch/{n}.wkt','w').write(g.wkt)
        plot.pic((1195,1090,1260,1160) if 'east' in n else (640,1020,700,1070),12,f'scratch/{n}.png',g,fl)
