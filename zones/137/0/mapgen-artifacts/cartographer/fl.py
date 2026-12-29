from geo import *
from shapely.geometry import MultiPolygon
def rnd(g): return shapely.set_precision(g,1)
def build():
    # walked floor; ledges east of the crevices are closed up, crevices stay open
    east=box(736,600,1500,1400); mid=box(714,860,744,1045); 
    E=W.buffer(3.2).buffer(-3.2)
    C=W.buffer(.9).buffer(-1.8).buffer(.9)
    M5=W.buffer(3.6).buffer(-3.6)
    F=shapely.union_all([E.intersection(east),M5.intersection(mid),C.intersection(box(440,600,737,1400))])
    F=F.buffer(-1.2).buffer(1.2)
    F=max(getattr(F,'geoms',[F]),key=lambda p:p.area)
    holes=[h for h in F.interiors if Polygon(h).area>75]
    return Polygon(F.exterior,holes)
if __name__=='__main__':
    F=build().simplify(1.2)
    print(F.is_valid,len(F.exterior.coords),[(tuple(round(v) for v in h.bounds),round(Polygon(h).area),len(h.coords)) for h in F.interiors])
    from PIL import Image,ImageDraw
    os.system('./xi crop 137 0 440,640 960,1380 --zoom 3 --maps texture:field >/dev/null; ./xi crop 137 0 940,640 1480,1290 --zoom 3 --maps texture:field > /dev/null')
    for a,b in((440,640,960,1380),(940,640,1480,1290)),: pass
    for bb in((440,640,960,1380),(940,640,1480,1290)):
        im=Image.open('views/texture.field-%d-%d-%d-%d-x3.png'%bb).convert('RGB');d=ImageDraw.Draw(im)
        for r in [F.exterior,*F.interiors]: d.line([((x-bb[0])*3,(y-bb[1])*3) for x,y in r.coords],fill=(230,0,0),width=2)
        im.save('views/fl%d.png'%bb[0])
