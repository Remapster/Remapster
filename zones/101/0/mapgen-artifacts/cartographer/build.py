"""Builds out/drawing.svg from the measured floor edge plus the choices made by eye below."""
import numpy as np, re
from PIL import Image, ImageDraw
from scipy import ndimage as N
from shapely.geometry import Polygon, LineString, MultiLineString, Point, box, MultiPolygon
from shapely.ops import unary_union, linemerge
S=2
def D(*p): return [(620+x*.53128, 430+y*.53128) for x,y in p]     # from the overview picture
o=np.load('scratch/o.npy')
def polys(mask):
    # pixel runs -> polygon union
    out=[]
    lab,n=N.label(mask)
    for i,s in enumerate(N.find_objects(lab)):
        m=lab[s]==i+1
        if m.sum()<200: continue
        y0,x0=s[0].start,s[1].start
        rs=[]
        for y,row in enumerate(m):
            d=np.diff(np.concatenate([[0],row.astype(int),[0]]))
            for a,b in zip(np.where(d==1)[0],np.where(d==-1)[0]): rs.append(box((x0+a)/S,(y0+y)/S,(x0+b)/S,(y0+y+1)/S))
        out.append(unary_union(rs))
    return unary_union(out)
big=lambda g:max(g.geoms,key=lambda a:a.area) if hasattr(g,'geoms') else g
# river from the texture: near-black and grey
tex=np.array(Image.open('views/texture.field-620-430-1520-1590-x2.png').convert('RGB')).astype(int)
R,G,B=tex[...,0],tex[...,1],tex[...,2]
dark=(tex.max(2)<52)&(G-(R+B)//2<9)
dark[:, :2*(835-620)]=False
g=N.binary_closing(N.gaussian_filter(dark.astype(float),1.5)>.5,iterations=4)
full=np.zeros_like(o); full[430*S:1590*S,620*S:1520*S]=g
lab,n=N.label(full); a=N.sum(full,lab,range(1,n+1))
riv=np.isin(lab,[i+1 for i,v in enumerate(a) if v>900])
river=polys(riv)
river=river.difference(box(1300,1440,1400,1500)).difference(box(1430,430,1500,480)).difference(box(1150,1418,1250,1450))
# bridge the four slabs
for x0,y0,x1,y1 in [(972,650,980,662),(1131,874,1140,886),(1003,938,1012,950),(1130,1161,1142,1175)]:
    river=river.union(river.intersection(box(x0-1,y0-3,x1+1,y1+3)).convex_hull)
river=river.buffer(1.2).buffer(-1.2)
river=unary_union([p for p in getattr(river,'geoms',[river]) if p.area>150])
print('river',[ [round(v) for v in p.bounds] for p in getattr(river,'geoms',[river])])
land=polys(o).union(river.buffer(1.5))
# walls and ruins that the mask cut out of the floor
fill=[box(850,1415,1080,1434),box(1000,1385,1040,1425),box(905,1452,965,1462),box(890,1450,935,1496),box(1065,1225,1105,1264)]
land=land.union(unary_union(fill))
# rock shelves above the floor that no player stands on
rock=[Polygon(D((1155,255),(1160,330),(1180,374),(1203,380),(1215,430),(1240,455),(1268,420),(1284,374),(1318,370),(1322,352),(1332,333),(1310,318),(1290,300),(1200,255))),
      Polygon(D((1395,655),(1403,628),(1445,620),(1445,715),(1370,752),(1352,745),(1356,700),(1393,682))),
      Polygon(D((958,1795),(990,1795),(990,1825),(958,1825))),Polygon(D((955,1860),(985,1855),(985,1880),(955,1880))),
      Polygon(D((897,1920),(925,1912),(925,1950),(897,1945))),
      Polygon(D((1435,45),(1467,45),(1463,72),(1450,85),(1435,85)))]
land=land.difference(unary_union(rock))
# land beyond the two west exits, the arms of the city and south of the chain of rocks
WX=792
chain=[(845,1470),(843,1478),(846,1488),(847,1503),(852,1512),(860,1519),(874,1517),(888,1519),(902,1521),(913,1518),(926,1521),(936,1520),(943,1510),(947,1499),(956,1490),(976,1486),(992,1489),(1003,1489),(1008,1478),(1011,1467),(1019,1459),(1034,1456),(1046,1456),(1054,1452)]
clip=Polygon([(792,814),(846,814),(846,800),(912,742),(912,600),(1010,560),(1480,430),(1480,1200),(1380,1480),(1240,1450),(1200,1390),(1137,1388),(1108,1464)]+chain[::-1]+[(845,1440),(836,1400),(800,1300),(790,1200),(845,1175),(845,1130),(792,1000)])
city=Polygon([(792,814),(844,814),(868,786),(878,796),(889,782),(882,769),(912,742),(912,600),(700,600),(700,814)])
land=land.union(box(846,1430,900,1500)).union(box(935,1400,960,1430))
land=big(land.intersection(clip).difference(city))
land=land.union(Polygon([(850,803),(866,786),(878,796),(889,782),(882,769),(911,743),(930,760),(890,830),(848,830)])).union(box(792,815,840,890)).difference(city)
land=big(land)
# smooth a little, then few points
land=land.buffer(2).buffer(-4).buffer(2)
land=big(land)
out=Polygon(land.exterior)
isl=[Polygon(h) for h in land.interiors if Polygon(h).area>250]
print('islands',[([round(v) for v in p.bounds],round(p.area)) for p in isl])
massif=max(isl,key=lambda p:p.area)
rd=lambda P:[(round(x),round(y)) for x,y in P]
def simp(ring,t):
    r=rd(LineString(ring).simplify(t).coords); 
    return [p for i,p in enumerate(r) if i==0 or p!=r[i-1]]
import json
json.dump({'out':simp(out.exterior.coords,1.8),'massif':simp(massif.exterior.coords,1.8),
 'river':[simp(p.exterior.coords,1.0) for p in getattr(river,'geoms',[river])],
 'river_holes':[len(p.interiors) for p in getattr(river,'geoms',[river])]},open('scratch/raw.json','w'))
r=json.load(open('scratch/raw.json'));print({k:len(v) for k,v in r.items()})
im=Image.open('views/walls.field-620-430-1520-1590-x2.png').convert('RGB');d=ImageDraw.Draw(im)
T=lambda P:[((x-620)*2,(y-430)*2) for x,y in P]
for k,c in (('out','yellow'),('massif','yellow')):
    d.line(T(r[k]),fill=c,width=3)
    for p in T(r[k]): d.ellipse((p[0]-3,p[1]-3,p[0]+3,p[1]+3),fill='red')
for p in r['river']: d.line(T(p),fill='cyan',width=2)
im.save('scratch/ov.png')
