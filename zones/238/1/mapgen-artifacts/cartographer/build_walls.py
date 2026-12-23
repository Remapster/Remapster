# Wall lines from the floor's hole rings and its non-bake exterior edges; prints svg elements.
import pickle,sys,math
from shapely.geometry import Polygon, LineString
m=pickle.load(open('scratch/floor.pkl','rb'))
p=list(m.geoms)[0] if hasattr(m,'geoms') else m
BUILT_HOLES={12,13}   # hostel blocks
SKIP_HOLES=set()
def runs(coords, closed, seglen_built=18):
    pts=[(round(x),round(y)) for x,y in coords]
    if closed and pts[0]==pts[-1]: pts=pts[:-1]
    n=len(pts)
    segs=[(pts[i],pts[(i+1)%n]) for i in range(n if closed else n-1)]
    cls=['b' if math.dist(a,b)>=seglen_built else 'n' for a,b in segs]
    # smooth: a short natural run between two built runs, total < 10px, becomes built
    return pts,segs,cls
def group(segs,cls,closed):
    # rotate so we start at a class change
    k=len(segs)
    if closed:
        start=next((i for i in range(k) if cls[i]!=cls[i-1]),0)
        segs=segs[start:]+segs[:start]; cls=cls[start:]+cls[:start]
    out=[]
    for s,c in zip(segs,cls):
        if out and out[-1][0]==c: out[-1][1].append(s[1])
        else: out.append([c,[s[0],s[1]]])
    def ln(ps): return sum(math.dist(ps[i],ps[i+1]) for i in range(len(ps)-1))
    changed=True
    while changed and len(out)>1:
        changed=False
        for i,(c,ps) in enumerate(out):
            if ln(ps)<10:
                j=i-1 if i>0 else 1
                if j<i: out[j][1]=out[j][1]+ps[1:]
                else: out[j][1]=ps+out[j][1][1:]
                del out[i]; changed=True; break
        # merge neighbours of the same class
        k=0
        while k<len(out)-1:
            if out[k][0]==out[k+1][0]: out[k][1]+=out[k+1][1][1:]; del out[k+1]
            else: k+=1
    return out
els=[]
holes=sorted(p.interiors,key=lambda h:-Polygon(h).area)
from shapely.geometry import box as _box
from shapely.ops import unary_union as _uu
OPEN=_uu([_box(812,508,852,556),_box(1708,1195,1730,1215),_box(1455,1436,1491,1530),_box(1366,1400,1578,1441),_box(1205,1430,1371,1444),_box(812,538,852,556),_box(1456,1508,1490,1530),_box(740,1556,880,1580)])
def emit(c,pts,closed_whole=False):
    if closed_whole: pts=pts+[pts[0]]
    ls=LineString(pts).difference(OPEN)
    parts=[g for g in (ls.geoms if hasattr(ls,'geoms') else [ls]) if not g.is_empty and g.length>2]
    if len(parts)==1 and list(parts[0].coords)==[tuple(map(float,q)) for q in pts] and closed_whole:
        pts=pts[:-1]
    else:
        for g in parts:
            _emit(c,[(round(x),round(y)) for x,y in g.coords],False)
        return
    _emit(c,pts,True)
def _emit(c,pts,closed_whole):
    cl='rm-s-wall_built' if c=='b' else 'rm-s-wall'
    d='M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if closed_whole else '')
    els.append(f'<path id="auto" class="{cl}" data-layer="walls" d="{d}"/>')
for i,h in enumerate(holes):
    if i in SKIP_HOLES: continue
    r=LineString(h.coords).simplify(1.8)
    pts,segs,cls=runs(r.coords,True)
    if i in BUILT_HOLES: cls=['b']*len(cls)
    g=group(segs,cls,True)
    if len(g)==1: emit(g[0][0],g[0][1][:-1],True)
    else:
        for c,ps in g: emit(c,ps)
# exterior: skip axis-aligned bake edges
e=LineString(p.exterior.coords).simplify(1.8)
pts=[(round(x),round(y)) for x,y in e.coords][:-1]
n=len(pts)
segs=[(pts[i],pts[(i+1)%n]) for i in range(n)]
cls=[]
for a,b in segs:
    def onbake(v): return abs(v-32*round(v/32))<=1.5 or abs(v-1230.5)<=1.5
    bake=((abs(a[0]-b[0])<=2 and onbake((a[0]+b[0])/2)) or (abs(a[1]-b[1])<=2 and onbake((a[1]+b[1])/2))) and math.dist(a,b)>=10
    cls.append('x' if bake else ('b' if math.dist(a,b)>=18 else 'n'))
for c,ps in group(segs,cls,True):
    if c!='x': emit(c,ps)
print('\n'.join(els))
print(len(els),file=sys.stderr)
# the dip east of the Windurst Walls path: floor nobody walks, outlined as a natural edge
import json
from shapely.geometry import shape, Point
w=json.load(open('walkable.geojson'))
g0=shape(w['features'][0]['geometry'])
extra=[]
for h in g0.interiors:
    if Polygon(h).contains(Point(1588,1195)):
        r=LineString(h.coords).simplify(1.8)
        pts=[(round(x),round(y)) for x,y in r.coords][:-1]
        extra.append('<path id="auto" class="rm-s-wall" data-layer="walls" d="M'+' L'.join(f'{x},{y}' for x,y in pts)+' Z"/>')
print('\n'.join(extra))
