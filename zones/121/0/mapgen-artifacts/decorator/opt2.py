import sys;sys.path.insert(0,'scratch')
from geo import *
from opt import others,keep
def run(t,band):
    g=tree(*t).buffer(.4); hidden=[];
    b=free.intersection(band)
    x0,_,x1,_=g.bounds; x=x0
    while x<x1:
        c=b.intersection(LineString([(x,1300),(x,1390)]))
        if c.length>3: hidden.append((c.intersection(g).length/c.length))
        x+=.5
    best=r=0
    for h in hidden:
        r=r+.5 if h>.66 else 0; best=max(best,r)
    return best, sum(h>.66 for h in hidden)/2, sum(hidden)/2
for k,band in [('tree-15',box(970,1335,1090,1374)),('tree-16',box(970,1335,1105,1374)),('tree-17',box(1080,1312,1142,1350))]:
    x,y,K,m=trees[k]; o=others(k); print(k,trees[k],run(trees[k],band)); res=[]
    for dx in range(-20,21,2):
        for dy in range(-20,21,2):
            if math.hypot(dx,dy)>20 or (k=='tree-16' and y+dy>1424) or unary_union([floor,walls]).contains(Point(x+dx,y+dy)): continue
            for mm in (m,not m):
              for KK in (.83,.87,.9):
                t=(x+dx,y+dy,KK,mm); g=tree(*t)
                if g.intersects(keep) or g.intersection(o).area>5: continue
                r=run(t,band); res.append((r[0]*2+r[1]+r[2]*.5+.2*math.hypot(dx,dy),r,t,round(g.intersection(free).area)))
    res.sort(); [print('  ',r) for r in res[:5]]
