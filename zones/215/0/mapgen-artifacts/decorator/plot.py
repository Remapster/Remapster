import sys; sys.path.insert(0,'scratch')
from geo import *
from r3 import composed
from PIL import Image, ImageDraw
D=paths('drawing.svg'); C=paths('out/decor.svg'); O=composed()
def pic(box,z,name,ways,floor):
    x0,y0,x1,y1=box; im=Image.new('RGB',(int((x1-x0)*z),int((y1-y0)*z)),'white'); d=ImageDraw.Draw(im,'RGBA')
    t=lambda r:[((x-x0)*z,(y-y0)*z) for x,y in r]
    def fill(g,c):
        for p in getattr(g,'geoms',[g]):
            if p.geom_type=='Polygon' and p.area:
                m=Image.new('L',im.size,0); q=ImageDraw.Draw(m); q.polygon(t(p.exterior.coords),fill=c[3])
                for h in p.interiors: q.polygon(t(h.coords),fill=0)
                im.paste(Image.new('RGB',im.size,c[:3]),mask=m)
    fill(floor,(240,220,120,255)); fill(ways,(60,140,255,120)); 
    for g in O.values():
        if g.intersects(__import__('shapely').box(*box)): fill(make_valid(g),(0,0,0,130))
    for r in rings(D['floor-200'][1])+rings(D['floor-100'][1]): d.line(t(r+[r[0]]),fill=(255,0,0,255),width=1)
    im.save(name)
if __name__=='__main__':
    pic((1195,1090,1260,1160),12,'scratch/p1.png',poly(C['ways-east'][1]),poly(D['floor-200'][1]))
    pic((640,1020,700,1070),12,'scratch/p2.png',poly(C['ways-west'][1]),poly(D['floor-100'][1]))
