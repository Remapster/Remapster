import re
from shapely.geometry import box,Polygon,LineString
from shapely.ops import unary_union,linemerge
W=2048
rm=unary_union([
 box(0,0,W,588.5).difference(box(1770,584,1798,590)),
 box(400,0,480,620),box(1570,0,1622,620),
 box(1848,580,W,1400),box(1765,654,W,785),box(1784,780,W,845),box(1765,845,W,970),box(1804,1035,W,1400),box(1784,1160,W,1300),
 box(632,588,858,748),box(850,588,1000,712),box(1000,588,1400,748),box(632,876,1400,1240)])
DROP={'lone-hall','arena','gilded-chamber','storage-chamber'}
HOME={'northwest-halls':'west-waterways','north-halls-west':'central-west-waterways','north-halls-east':'central-east-waterways','northeast-halls':'east-waterways','far-east-north':'east-waterways','far-east-south':'southeast-halls'}
def parts(g,t): return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type==t and not p.is_empty]
def simp(c):
    c=[(round(x),round(y)) for x,y in c]; o=[]
    for p in c:
        if not o or o[-1]!=p:o.append(p)
    ch=True
    while ch and len(o)>2:
        ch=False
        for i in range(1,len(o)-1):
            a,m,b=o[i-1:i+2]
            if (m[0]-a[0])*(b[1]-m[1])==(m[1]-a[1])*(b[0]-m[0]): o.pop(i);ch=True;break
    return o
def subs(d): 
    r=[]
    for s in re.findall(r'M[^M]+',d):
        c=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)]
        if 'Z' in s: c.append(c[0])
        r.append(c)
    return r
def dl(c):
    c=simp(c); z=c[0]==c[-1]
    if z:
        c=c[:-1]
        while len(c)>4:
            a,m,b=c[-1],c[0],c[1]
            if (m[0]-a[0])*(b[1]-m[1])==(m[1]-a[1])*(b[0]-m[0]): c.pop(0)
            else: break
    return 'M'+' L'.join(f'{x},{y}' for x,y in c)+(' Z' if z else '')
src=open('scratch/start.svg').read(); head=src[:src.index('<g id=')]
out={};fl={};names={};seen=set()
nx=[max(int(n) for n in re.findall(r'id="(?:ledge|wall|floor)-(\d+)"',src))]
def new(k): nx[0]+=1; return f'{k}-{nx[0]}'
for gid,name,body in re.findall(r'<g id="([^"]+)" data-name="([^"]+)">\n(.*?)</g>',src,re.S):
    names[gid]=name
    if gid in DROP: continue
    h=HOME.get(gid,gid); L=out.setdefault(h,[])
    for i,rest,d in re.findall(r'<path id="([^"]+)"([^>]*?) d="([^"]+)"/>',body):
        S=subs(d)
        if i.startswith('floor'):
            p=Polygon(S[0],S[1:]).difference(rm)
            layer=re.search('data-layer="([^"]+)',rest)[1]
            if layer=='floor-L0': fl.setdefault(h,[]).append((i,p))
            else:
                for q in parts(p,'Polygon'): L.append((q.area,f'<path id="{i}"{rest} d="{dl(q.exterior.coords)}"/>'))
        else:
            ps=[]
            for c in S:
                g=LineString(c).difference(rm); q=parts(g,'LineString')
                if len(q)>1: q=parts(linemerge(q),'LineString')
                ps+=[x for x in q if x.length>=2]
            ps.sort(key=lambda x:-x.length)
            for j,x in enumerate(ps): L.append((0,f'<path id="{i if j==0 else new(i.split("-")[0])}"{rest} d="{dl(x.coords)}"/>'))
C=lambda g,a,b:out[g].append((0,f'<path id="{new("wall")}" class="rm-s-wall_built" data-layer="walls" d="M{a[0]},{a[1]} L{b[0]},{b[1]}"/>'))
for g,x,y,ax in [('west-waterways',440,620,'h'),('central-west-waterways',824,748,'h'),('central-west-waterways',824,876,'h'),('central-east-waterways',1208,748,'h'),('central-east-waterways',1208,876,'h'),('east-waterways',1592,620,'h'),
 ('west-waterways',632,684,'v'),('west-waterways',632,940,'v'),('southwest-halls',632,1196,'v'),('east-waterways',1400,684,'v'),('east-waterways',1400,940,'v'),('southeast-halls',1400,1196,'v'),
 ('east-waterways',1848,620,'v'),('southeast-halls',1848,1004,'v'),('east-waterways',1784,812,'v'),('southeast-halls',1784,1196,'v')]:
    C(g,*(((x-16,y),(x+16,y)) if ax=='h' else ((x,y-16),(x,y+16))))
for g,y in [('east-waterways',584),('east-waterways',654),('southeast-halls',970)]: C(g,(1780,y),(1788,y))
s=head
for g,L in out.items():
    F=[]; u=unary_union([p for _,p in fl.get(g,[])]); ids=[i for i,_ in sorted(fl.get(g,[]),key=lambda t:-t[1].area)]
    for q in sorted(parts(u,'Polygon'),key=lambda q:-q.area):
        i=ids.pop(0) if ids else new('floor')
        F.append(f'<path id="{i}" class="rm-f-floor_built" data-layer="floor-L0" d="'+' '.join(dl(r.coords) for r in [q.exterior,*q.interiors])+'"/>')
    print(g,len(F),len(L))
    if F or L: s+=f'<g id="{g}" data-name="{names[g]}">\n'+'\n'.join(F+[e for _,e in L])+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n')
