import sys,shapely
sys.path.insert(0,'.')
from PIL import Image,ImageDraw
png,x0,y0,z,out,*w=sys.argv[1:]
x0,y0,z=float(x0),float(y0),float(z)
im=Image.open(png).convert('RGB');d=ImageDraw.Draw(im)
for q,c in zip(w,['#ff2020','#20c0ff','#ffe000']):
    g=shapely.from_wkt(open(q).read())
    for p in getattr(g,'geoms',[g]):
        for r in ([p.exterior,*p.interiors] if p.geom_type=='Polygon' else [p]):
            d.line([((x-x0)*z,(y-y0)*z) for x,y in r.coords],fill=c,width=2)
im.save(out)
