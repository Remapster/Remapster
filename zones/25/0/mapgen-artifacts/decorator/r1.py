import re,math,json
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
src=open('scratch/gen.py').read()
pre=src[:src.index("# river\n")]
ns={}; exec(pre.replace("open('drawing.svg')","open('drawing.svg')"),ns)
P,geo,lines,S,pth=ns['P'],ns['geo'],ns['lines'],ns['S'],ns['pth']
w=lambda k:P['wall-%d'%k]; r=lambda k:w(k)[::-1]
T=open('scratch/decor-r0.svg').read()
def attr(i,k,v):
    global T
    T,c=re.subn(rf'(<[^>]*id="{re.escape(i)}"[^>]*? {k}=")[^"]*"',lambda m:m.group(1)+v+'"',T); assert c==1,(i,k,c)
END=[tuple(p) for p in json.load(open('scratch/end.json'))]
river=w(5)+w(6)+w(4)+END+r(3)+r(9)+r(2)+r(8)+r(7)+r(1)
attr('water.river','d',pth(river))
isl=[re.search(rf'id="islet-{k}"[^>]* d="([^"]+)"',T).group(1) for k in(1,2)]
sea=[(0,0),(604,0),(598,150),(590,280)]+w(62)+r(46)+w(63)+[(1622,1930),(1616,2048),(0,2048)]
attr('water.sea','d',' '.join([pth(sea),pth(w(64)[:-1])]+isl))
fl=unary_union(geo);ln=unary_union(lines);riv=Polygon(river).buffer(0);seaP=Polygon(sea).buffer(0)
labs=[box(*b).buffer(4) for b in json.load(open('scratch/keep.json'))]
items={}
for m in re.finditer(r'<use id="((conifer|mountain|hill)-\d+)"[^>]*x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"[^>]*/>',T):
    i,kd,x,y,W=m.groups();k=float(W)/S[kd]['size_px'][0]
    ax,ay=S[kd]['anchor_px'];items[i]=[kd,float(x)+ax*k,float(y)+ay*k,k,'scale(-1' in m.group(0)]
def sil(i,x=None,y=None):
    kd,a,b,k,_=items[i];x=a if x is None else x;y=b if y is None else y
    if kd=='conifer':return Polygon([(x-15*k,y-13*k),(x-6*k,y-40*k),(x,y-54*k),(x+6*k,y-40*k),(x+15*k,y-13*k),(x+2,y-11*k),(x+2,y),(x-2,y),(x-2,y-11*k)])
    W,H=(108*k,76*k) if kd=='mountain' else (30*k,31*k)
    if kd=='mountain':return Polygon([(x-W/2,y),(x-W*.31,y-H*.6),(x,y-H),(x+W*.31,y-H*.6),(x+W/2,y)])
    return Polygon([(x-W/2,y),(x-W*.2,y-H*.5),(x,y-H),(x+W*.2,y-H*.5),(x+W/2,y)])
GAPS=[(941,849),(1104,880),(977,1102),(1328,876),(1296,911),(1296,1007),(1329,1360),(1296,1392),(1231,1425)]
bare=unary_union([Point(g).buffer(12) for g in GAPS]+[box(1518,1466,1542,1488),box(674,938,684,949).buffer(3),box(1272,1342,1282,1352).buffer(3)])
hard=unary_union([fl.buffer(3),ln.buffer(4),riv,seaP.buffer(4)]+labs)
def ok(i,x,y,skip):
    s=sil(i,x,y);t=items[i][0]=='conifer'
    if t:
        if not fl.contains(s) or s.distance(ln)<2.6 or s.intersects(bare): return False
        for j,o in items.items():
            if j==i or j in skip or o[0]!='conifer':continue
            if math.dist((x,y),o[1:3])<30 or sil(j).intersects(s): return False
        return True
    if s.intersects(hard):return False
    return all(j==i or j in skip or o[0]=='conifer' or sil(j).intersection(s).area<12 for j,o in items.items())
def move(i,tx,ty,reach,skip):
    c=[(dx*dx+dy*dy,tx+dx,ty+dy) for dx in range(-reach,reach+1) for dy in range(-reach,reach+1) if dx*dx+dy*dy<=reach*reach]
    for d,x,y in sorted(c):
        if ok(i,round(x),round(y),skip):return round(x),round(y)
def put(i,x,y):
    kd,_,_,k,mir=items[i];items[i][1:3]=[x,y];sw,sh=S[kd]['size_px'];ax,ay=S[kd]['anchor_px']
    if kd=='conifer': attr(i,'width','%.1f'%(sw*k));attr(i,'height','%.1f'%(sh*k))
    attr(i,'x','%.1f'%(x-ax*k));attr(i,'y','%.1f'%(y-ay*k))
    if mir:attr(i,'transform',f'translate({2*x} 0) scale(-1 1)')
exec(open('scratch/plan.py').read())
open('out/decor.svg','w').write(T)
