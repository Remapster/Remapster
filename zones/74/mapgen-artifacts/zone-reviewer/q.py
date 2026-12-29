import json
from PIL import Image
import shapely.geometry as g, shapely.ops as o
doors={1:[(960,864),(960,928),(800,1024)],2:[(1152,992),(992,896)],3:[(1024,1184),(864,1088)],4:[(960,1120),(1088,928)],5:[(992,1024),(1056,1024),(1024,864)],6:[(1024,832)],7:[(1024,896),(1024,960)]}
for m,ds in doors.items():
    fs=[g.shape(f['geometry']).buffer(0) for f in json.load(open(f'maps/{m}/walkable.geojson'))['features'] if f['properties']['level']==0]
    u=o.unary_union(fs)
    for x,y in ds:
        r=[]
        for d in range(-6,7,2):
            h=u.intersection(g.LineString([(x-15,y+d),(x+15,y+d)])).length
            w=u.intersection(g.LineString([(x+d,y-15),(x+d,y+15)])).length
            r.append((round(h,1),round(w,1)))
        print(m,(x,y),r)
def s(m,box,pts):
    im=Image.open(f'maps/{m}/views/map-{box}-x3.png').convert('RGB'); x0,y0=map(int,box.split('-')[:2])
    print(m,[(p,'#%02x%02x%02x'%im.getpixel(((p[0]-x0)*3,(p[1]-y0)*3))) for p in pts])
s(1,'704-704-1344-1344',[(755,880),(880,880),(960,840),(960,1025),(880,1010),(1010,880),(960,1152)])
s(2,'832-704-1344-1344',[(850,850),(1010,1010),(1024,900),(1110,1110)])
s(3,'704-832-1344-1344',[(850,920),(945,1075),(820,1010),(945,1010),(820,1140),(850,1250)])
s(4,'832-704-1344-1344',[(980,790),(1005,940),(945,1010),(850,1000),(1070,880),(1005,1068),(980,1250)])
s(5,'832-704-1344-1344',[(1005,815),(945,880),(1005,940),(850,980),(1005,1005)])
s(6,'832-704-1344-1088',[(980,890),(1010,785),(880,910)])
s(7,'832-704-1216-1216',[(1005,848),(945,910),(1000,1005)])
