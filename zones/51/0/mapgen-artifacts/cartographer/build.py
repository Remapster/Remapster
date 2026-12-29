import sys; sys.path[:0]=['.','scratch']
import numpy as np, json, re, measure, shapely
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import LineString, Polygon, Point, box, MultiLineString, MultiPolygon
from shapely.ops import unary_union, linemerge, substring
from ext import thin, lines, X0, Y0
rng=np.load('scratch/rng.npy'); h=np.load('scratch/h.npy'); sl=np.load('scratch/slope.npy')
ok=np.isfinite(h)
def parts(g): return [p for p in getattr(g,'geoms',[g]) if not p.is_empty]
def poly(mask,k=1,o=(X0,Y0)): return measure.mask_polygon(mask,k,o)
exits=[(id,(x,y)) for id,x,y in re.findall(r'\| (z1f\w) \| (?!inside)[^|]*\| [^|]*\| \((\d+), (\d+)\)',open('brief.md').read())]
exits={i:(int(x),int(y)) for i,(x,y) in exits}
towers=[Point(784,591),Point(432,1010),Point(1616,944)]
OP=[tuple(map(int,m)) for m in re.findall(r'\((\d+), (\d+)\) to \((\d+), (\d+)\)',[l for l in open('brief.md') if l.startswith('| land.ops[1]')][0])]
arch=unary_union([box(*b).buffer(5) for b in OP])
# --- sea in the data, floor
sea=np.zeros_like(ok); sea[656-Y0:849-Y0,496-X0:689-X0]=(np.abs(h-6.4)<.45)[656-Y0:849-Y0,496-X0:689-X0]
sea=nd.binary_opening(sea,iterations=3); seaP=poly(nd.binary_dilation(sea,iterations=2))
m=ok&~nd.binary_dilation(sea,iterations=2)
m=np.pad(m,60); yy,xx=np.ogrid[-6:7,-6:7]; disc=xx*xx+yy*yy<=36
op=nd.binary_opening(m,disc)
lab,n=nd.label(~op); sz=np.bincount(lab.ravel())
for i in range(1,n+1):
    if sz[i]<500: op[lab==i]=True
sm=nd.gaussian_filter(op.astype(float),6)>.5
lab,n=nd.label(sm); sz=np.bincount(lab.ravel()); sm=np.isin(lab,[i for i in range(1,n+1) if sz[i]>4000])
floor=poly(sm,1,(X0-60,Y0-60)).simplify(2.2)
print('floor parts',len(parts(floor)),[ [round(v) for v in Polygon(r).bounds] for p in parts(floor) for r in p.interiors])
# --- ponds
ponds=[]
for (a,b,c,d),lev in (((966,1382,990,1407),15),((869,1412,895,1438),15),((1249,996,1274,1022),23),((1186,898,1210,923),23)):
    r,k,o=measure.heights('land',a,b,c,d); q=np.nan_to_num(r,nan=99)<lev+.25
    q=nd.binary_closing(np.pad(q,8),iterations=4)[8:-8,8:-8]; l,n=nd.label(q); q=l==1+np.argmax(np.bincount(l.ravel())[1:])
    p=max(parts(poly(q,k,o)),key=lambda g:g.area); ponds.append(Polygon(p.buffer(1.5).buffer(-1.5).exterior).simplify(1.2)); print('pond',ponds[-1].bounds,round(ponds[-1].area))
pondU=unary_union(ponds)
# --- tunnels
tr,k,o=measure.heights('tunnels',X0,Y0,1760,1840); t=np.isfinite(tr).reshape(1590,4,1440,4).mean((1,3))>.4
th=np.nanmean(np.where(np.isfinite(tr),tr,np.nan).reshape(1590,4,1440,4)[:,1,:,1:3],axis=2)
lab,n=nd.label(nd.binary_closing(t,iterations=2),np.ones((3,3))); tun=[]
for i in range(1,n+1):
    mk=lab==i
    if mk.sum()<150: continue
    L=[LineString(l) for l in lines(thin(mk),prune=9) if len(l)>1]; c=max(parts(linemerge(MultiLineString(L))),key=lambda g:g.length)
    e=[Point(p) for p in exits.values()]; near=min(exits,key=lambda q:c.distance(Point(exits[q])))
    d=c.project(Point(exits[near]))
    H=lambda p:(th[int(p[1])-Y0,int(p[0])-X0])
    hs=[H(c.interpolate(s).coords[0]) for s in (3,c.length-3)]
    if hs[0]<hs[1]: c=c.reverse(); d=c.length-d
    # covered: land lies over it
    s0=0
    for s in range(0,int(d)):
        x,y=c.interpolate(s).coords[0]; g=h[int(y)-Y0,int(x)-X0]
        if not np.isfinite(g) or g-H((x,y))>2: s0=s; break
    w=mk.sum()/c.length
    tun.append(dict(c=c,exit=near,d=d,s0=s0,w=w)); print('tunnel',near,'len',round(c.length),'cover from',s0,'zone line',round(d),'dist',round(c.distance(Point(exits[near])),1),'w',round(w,1),[tuple(map(round,c.coords[0])),tuple(map(round,c.coords[-1]))])
# --- banks
M=((rng>1.1)&(rng<200)).reshape(1590,4,1440,4).any((1,3)); M|=np.nan_to_num(sl)>1.0
M&=~sea
lab,n=nd.label(M,np.ones((3,3))); sz=np.bincount(lab.ravel()); M=np.isin(lab,[i for i in range(1,n+1) if sz[i]>=18])
M=nd.binary_closing(np.pad(M,5),iterations=1)[5:-5,5:-5]
hl,n=nd.label(~M); sz=np.bincount(hl.ravel()); M|=np.isin(hl,[i for i in range(1,n+1) if sz[i]<30])
B=[LineString(l) for l in lines(thin(M),prune=9) if len(l)>1]
bad=unary_union([arch]+[p.buffer(17) for p in towers]+[pondU.buffer(3)]+[box(1622,770,1660,872),box(1398,1190,1420,1215)])
print("M",M.sum(),len(B)); B=linemerge(MultiLineString(B)); print(B.length,bad.area); B=[g for x in parts(B) for g in parts(x.difference(bad))]
# keep only what lies in the floor
print("a",len(B)); F=floor.buffer(1.5); B=[g for x in B for g in parts(x.intersection(F)) if g.geom_type=='LineString']
print("b",len(B)); mouth=unary_union([substring(q['c'],max(0,q['s0']-6),q['s0']+9).buffer(5.5) for q in tun]); 
B=[g for x in B for g in parts(x.difference(mouth))]
B=[g for x in parts(linemerge(MultiLineString(B))) for g in [x]]
allB=MultiLineString(B)
def conn(g,i):
    a=[Point(g.coords[0]),Point(g.coords[-1])]
    return sum(any(j!=i and q.distance(p)<3 for j,q in enumerate(B)) for p in a)
B=[g for i,g in enumerate(B) if g.length>=20 or (g.length>=4 and conn(g,i)>0)]
B=[g.simplify(1.5) for g in B]
# --- edges
W=[]
for b in re.findall(r'data-trace="land"[^>]* d="([^"]+)"',open('walls.svg').read()):
    for s in b.split('M')[1:]:
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)]
        if len(p)>1: W.append(LineString(p))
W=unary_union(W)
edgeN=W.buffer(7)
im=np.array(Image.open('gamemap.webp').convert('RGBA')).astype(float); d=nd.gaussian_filter(im[...,2]-im[...,0],1.6); d=nd.zoom(d,4,order=1)
seaG=((d+130)*1.6)>100
seaG[:,:100]=False; lab,n=nd.label(seaG); sz=np.bincount(lab.ravel()); seaG=np.isin(lab,[i for i in range(1,n+1) if sz[i]>9000]); 
lab,n=nd.label(~seaG); sz=np.bincount(lab.ravel()); seaG|=np.isin(lab,[i for i in range(1,n+1) if sz[i]<9000])
S=poly(seaG,1,(0,0)); frame=box(0,0,2048,2048)
off=lambda P:[(x+64,y+64) for x,y in P]
NW=[(497,365),(492,390),(478,398),(468,430),(455,465),(432,490),(415,470),(390,442),(370,438),(330,442),(300,438),(280,445),(262,412),(215,408),(212,425),(195,437),(155,452),(142,492),(165,520),(188,545),(180,565),(140,575),(110,600),(95,635),(65,680),(35,697),(20,685)]
WL=[(20,857),(55,818),(80,820),(90,850),(97,900),(85,930),(65,970),(30,980),(20,985)]
IN=[(20,1245),(40,1235),(100,1205),(165,1215),(200,1240),(260,1262),(300,1230),(340,1150),(250,1060),(215,980),(200,890),(230,860),(290,805),(350,830),(400,800),(470,760),(490,700),(550,640),(600,560),(615,480),(650,430),(700,430),(800,500),(890,610),(950,660),(1050,640),(1150,655),(1165,640),(1140,575),(1110,515),(1190,480),(1235,430),(1250,380),(1258,335),(497,335)]
SE=[(1900,718),(1870,720),(1825,720),(1785,765),(1770,800),(1752,850),(1722,888),(1650,900),(1560,980),(1500,1010),(1490,1150),(1420,1300),(1330,1220),(1250,1190),(1150,1290),(1050,1350),(1030,1450),(1025,1550),(1015,1640),(970,1680),(820,1620),(745,1640),(725,1650),(745,1700),(795,1762),(755,1812),(690,1808),(620,1855),(540,1880),(460,1884),(460,1915),(1900,1915)]
isl=Polygon(off([(1150,1485),(1270,1500),(1330,1560),(1325,1700),(1290,1790),(1225,1805),(1150,1680),(1100,1610),(1110,1530)]))
hand=unary_union([Polygon(off(NW+WL+IN)).buffer(0),Polygon(off(SE)).buffer(0).difference(isl)])
S=unary_union([S,hand]).buffer(4).buffer(-4)
nof=unary_union([box(0,0,88,2048),box(1955,0,2048,2048),box(0,1970,2048,2048),box(0,0,2048,403)])
land=frame.difference(S).difference(seaP.buffer(3))
extra=land.difference(floor); extra=unary_union([g for g in parts(extra.buffer(-9).buffer(9.5)) if g.area>900 and g.intersection(floor.buffer(1)).area>=0])
land=unary_union([floor,extra]).buffer(.6).buffer(-.6)
land=unary_union([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>4000]) for p in parts(land) if p.area>4000])
json.dump(dict(floor=shapely.to_wkt(floor),land=shapely.to_wkt(land),W=0),open('scratch/geo.json','w'))
import pickle; pickle.dump(dict(S=S,seaP=seaP,floor=floor,land=land,ponds=ponds,tun=tun,B=B,edgeN=edgeN,exits=exits,nof=nof,towers=towers),open('scratch/geo.pkl','wb'))
from PIL import ImageDraw
g=Image.open('views/gamemap-64-64-1984-1984-x1.png').convert('RGB'); pic=Image.new('RGB',(2048,2048),(200,200,200)); pic.paste(g,(64,64)); dr=ImageDraw.Draw(pic)
def dl(l,c,w=2): dr.line([tuple(q) for q in l.coords],fill=c,width=w)
for p in parts(land):
    for r in [p.exterior,*p.interiors]: dl(LineString(r.coords),(0,60,220),3)
for p in parts(floor):
    for r in [p.exterior,*p.interiors]: dl(LineString(r.coords),(220,120,0),1)
for l in B: dl(l,(90,0,0),2)
for q in tun: dl(q['c'],(0,140,0),2)
for p in ponds: dl(LineString(p.exterior.coords),(0,150,200),2)
pic.crop((64,300,2000,1984)).save('scratch/all.png'); print(len(B))
