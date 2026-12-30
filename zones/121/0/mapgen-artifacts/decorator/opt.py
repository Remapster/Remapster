import sys;sys.path.insert(0,'scratch')
from geo import *
from chk import hid
keep=unary_union([box(1287,1388,1301,1452),box(938,1249,1192,1298),box(1052,1100,1172,1136),box(1165,1208,1202,1240)])
others=lambda k: unary_union([tree(*t) for a,t in trees.items() if a!=k]+list(trunks.values()))
for k in ['tree-2','tree-11','tree-12','tree-17','tree-15','tree-16']:
    x,y,K,m=trees[k]; o=others(k); res=[]
    of=free.contains(Point(x,y))
    for dx in range(-20,21,2):
        for dy in range(-20,21,2):
            if math.hypot(dx,dy)>20: continue
            if not of and free.buffer(1).contains(Point(x+dx,y+dy)): continue
            for mm in (m,not m):
                for KK in (.83,):
                    g=tree(x+dx,y+dy,KK,mm)
                    if g.intersects(keep) : continue
                    ov=g.intersection(o).area
                    if ov>5: continue
                    a,cut=hid((x+dx,y+dy,KK,mm))
                    # small pieces beside an open way count little
                    sev=sum(sorted(q[2] for q in c)[-2] if c!='all' else 999 for c in cut)
                    res.append((sev+a+1.5*math.hypot(dx,dy),sev,a,x+dx,y+dy,mm,cut))
    res.sort(key=lambda r:r[0]); print(k,(x,y,m),'onfloor' if of else '')
    for r in res[:4]: print('   ',r)
    z=[r for r in res if r[1]<20]; print('   best uncut',z[:2])
