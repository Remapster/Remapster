import sys;sys.path.insert(0,'scratch')
from geo import *
C=[(755,633),(723,754),(584,909),(820,1041),(788,1079),(653,1192),(976,1045),(992,1105),(1000,1202),(1263,913),(1217,959),(1265,1199),(1276,1342),(1329,1330),(845,1362),(1385,1535)]
def width(p):
    r=[99]
    for k in range(12):
        a=k*math.pi/12; c,q=60*math.cos(a),60*math.sin(a)
        g=free.intersection(LineString([(p.x-c,p.y-q),(p.x+c,p.y+q)]))
        r+=[l.length for l in getattr(g,'geoms',[g]) if l.distance(p)<.01]
    return min(r)
def place(trees,extra):
    T=unary_union([tree(*t) for t in trees.values()]+list(trunks.values())+extra); out=[]
    # tree-2 crown etc: 1.5 px clear
    for i,(cx,cy) in enumerate(C,1):
        best=None
        for dx in range(-10,11):
            for dy in range(-10,11):
                d=math.hypot(dx,dy)
                if d>10: continue
                p=Point(cx+dx,cy+dy)
                if not free.contains(p): continue
                # way width: shortest chord through the middle
                w=width(p)
                h0=min(17,45*(w/3)/14.3)
                for f in (1,.94,.88,.83,.7,.6):
                    h=h0*f; K=h/45
                    if h<7: break
                    b=box(p.x-7.2*K,p.y-h/2,p.x+7.2*K,p.y+h/2)
                    m=1.2 if w<24 else 2.5
                    if not free.contains(b.buffer(m)) or T.distance(b)<2: continue
                    s=d-1.2*min(h,14)
                    if best is None or s<best[0]: best=(round(s,1),p.x,p.y,round(h,1),round(w,1),round(d,1))
        out.append((i,(cx,cy),best))
    return out
if __name__=='__main__':
    trees.update({'tree-11':(1352,1222,.83,True),'tree-12':(1275,1303,.83,False),'tree-15':(1010,1412,.87,True),'tree-16':(1055,1414,.87,False),'tree-17':(1136,1401,.85,False)})
    for r in place(trees,[]): print(r)
