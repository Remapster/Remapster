import json,re,sys
from PIL import Image,ImageDraw
from shapely.geometry import shape,box
X0,Y0,X1,Y1=1225,1205,1285,1265;Z=16
im=Image.new('RGB',((X1-X0)*Z,(Y1-Y0)*Z),'white');d=ImageDraw.Draw(im)
T=lambda p:[((x-X0)*Z,(y-Y0)*Z) for x,y,*_ in p]
def geo(f,c):
    for q in json.load(open(f))['features']:
        g=shape(q['geometry']).buffer(0)&box(X0,Y0,X1,Y1)
        for a in getattr(g,'geoms',[g]):
            if a.geom_type=='Polygon' and not a.is_empty:
                d.polygon(T(a.exterior.coords),fill=c)
                for i in a.interiors:d.polygon(T(i.coords),fill='white')
geo('walkable.geojson','#f0a090');geo('reachable.geojson','#90d090')
for q in json.load(open('stops.geojson'))['features']:
    g=shape(q['geometry'])
    if g.intersects(box(X0,Y0,X1,Y1)):
        print(q['properties'],[tuple(round(v) for v in p[:2]) for a in getattr(g,'geoms',[g]) for p in a.coords])
        for a in getattr(g,'geoms',[g]):d.line(T(a.coords),fill='blue',width=4)
s=open('out/drawing.svg').read()
for i,p in re.findall(r'id="(wall-[^"]*)"[^>]* d="([^"]*)"',s):
    d.line(T([tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',p)]),fill='black',width=5)
for v in range(X0,X1,5):d.line(T([(v,Y0),(v,Y1)]),fill='#ccc');d.text(((v-X0)*Z,0),str(v),fill='black')
for v in range(Y0,Y1,5):d.line(T([(X0,v),(X1,v)]),fill='#ccc');d.text((0,(v-Y0)*Z),str(v),fill='black')
im.save('scratch/neck.png')
