import json,sys,re,numpy as np
from PIL import Image,ImageDraw,ImageFont
from shapely.geometry import shape,Polygon,LineString
from lxml import etree
Image.MAX_IMAGE_PIXELS=None
FL=[(f['properties'],shape(f['geometry'])) for f in json.load(open('walkable.geojson'))['features']]
def lines(fn='walls.svg'):
    r=[]
    for e in etree.parse(fn).iter('{*}path'):
        d=e.get('d')
        if not d or 'Z' in d and 0: continue
        subs=[[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',s)]+(['Z'] if 'Z' in s.upper() else []) for s in re.split('M',d) if s.strip()]
        for s in subs:
            if s[-1]=='Z': s=s[:-1]+[s[0]]
            r.append((e,s))
    return r
def render(box,z,out,draw=True,own=None):
    x0,y0,x1,y1=box
    im=Image.new('RGB',((x1-x0)*z,(y1-y0)*z),(150,140,130));d=ImageDraw.Draw(im)
    T=lambda p:[((x-x0)*z,(y-y0)*z) for x,y in p]
    cols={0:(205,225,190),1:(190,215,240),2:(235,205,230)}
    for p,s in FL:
        if p['level']!=0: continue
        for g in getattr(s,'geoms',[s]):
            m=Image.new('L',im.size,0);md=ImageDraw.Draw(m)
            md.polygon(T(g.exterior.coords),fill=255)
            for i in g.interiors: md.polygon(T(i.coords),fill=0)
            im.paste(cols.get(p['piece'],(240,220,150)),mask=m)
    f=ImageFont.load_default(size=11)
    if draw:
        for e,s in lines():
            xs=[p[0] for p in s];ys=[p[1] for p in s]
            if max(xs)<x0 or min(xs)>x1 or max(ys)<y0 or min(ys)>y1: continue
            c=(220,30,30) if e.get('data-trace')=='plateau' else (30,60,230)
            if e.get('data-kind')=='cliff' and e.get('data-trace')=='plateau': c=(200,110,0)
            d.line(T(s),fill=c,width=2)
            m=T(s)[len(s)//2]; d.text(m,e.get('id')[6:],fill=(0,0,0),font=f)
    if own:
        for e,s in lines(own):
            if e.get('data-layer','').startswith('floor') or e.get('data-layer')=='context': continue
            d.line(T(s),fill=(120,0,160),width=3)
    for x in range(-(-x0//32)*32,x1,32): d.line([((x-x0)*z,0),((x-x0)*z,6)],fill=0); d.text(((x-x0)*z,6),str(x),fill=(0,0,120),font=f)
    for y in range(-(-y0//32)*32,y1,32): d.line([(0,(y-y0)*z),(6,(y-y0)*z)],fill=0); d.text((8,(y-y0)*z-6),str(y),fill=(0,0,120),font=f)
    im.save(out)
if __name__=='__main__':
    a=list(map(int,sys.argv[1:6]));render(a[:4],a[4],sys.argv[6],own=sys.argv[7] if len(sys.argv)>7 else None)
