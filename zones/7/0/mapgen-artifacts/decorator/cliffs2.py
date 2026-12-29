"""Remarks tor-cliff-lines, tor-fine-lines: cliff lines and rock faces of Parradamo Tor from the bare gaps between the floors of
drawing.svg. One even width W: where a gap is wide, a line inside it along each edge; where it is under 2 W, one line down its middle."""
import sys, math, numpy as np; sys.path.insert(0,'scratch')
from tor import *; from gaps import ink as wallink
from shapely.geometry import LineString, Point, MultiLineString
from shapely.ops import linemerge
from shapely import prepare
from scipy.spatial import Voronoi
W=.5; MIN=float(sys.argv[1]) if len(sys.argv)>1 else 5
P=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and not p.is_empty]
def middle(G,O):
    pts=[]
    for r in [G.exterior,*G.interiors]:
        n=int(r.length/.05)+4; pts+=[r.interpolate(i/n,normalized=True).coords[0] for i in range(n)]
    pts=np.array(pts); v=Voronoi(pts); prepare(G); segs=[]
    for (a,b),(i,j) in zip(v.ridge_points,v.ridge_vertices):
        if i<0 or j<0: continue
        c,e=v.vertices[i],v.vertices[j]; m=(c+e)/2
        r=np.hypot(*(pts[a]-m)); d=np.hypot(*(pts[a]-pts[b]))
        if r>.8 or r<.085 or d<2*r*math.sin(math.radians(62)): continue
        l=LineString([c,e])
        if l.length>0 and G.contains(Point(m)): segs.append(l)
    if not segs: return []
    m=linemerge(MultiLineString(segs)); m=[m] if m.geom_type=='LineString' else list(m.geoms)
    m=[x for x in m if x.length>.35]
    if O.is_empty: return m
    out=[]
    for x in m:
        x=x.difference(O.buffer(-.25)); out+=[q for q in getattr(x,'geoms',[x]) if q.length>.3]
    return out
def d(p):
    return ' '.join('M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in r.coords[:-1])+' Z' for r in [p.exterior,*p.interiors] if len(r.coords)>3)
joined=[0]
def build():
    tor=unary_union(list(load().values())); F=unary_union([g for _,g in all_floor()])
    src=open('drawing.svg').read(); rocks=[]
    for t in re.findall(r'<path [^>]*data-layer="walls"[^>]*>',src):
        p=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',re.search(r' d="([^"]*)"',t)[1])]
        if 'Z' in t and len(p)>2: rocks.append(Polygon(p).buffer(0))
    rocks=unary_union(rocks).buffer(.3)
    gaps=[g for g in P(tor.buffer(12).envelope.difference(F)) if g.area>MIN and g.distance(tor)<.01 and g.intersection(rocks).area<=.6*g.area]
    # the hills and rocks that touch the Tor keep their own wall line and inside
    solid=unary_union([rocks.buffer(-.3),wallink()]); gaps=[q for g in gaps for q in P(g.difference(solid)) if q.area>.5 and q.distance(tor)<.01]
    res=[]
    for g in sorted(gaps,key=lambda g:-g.area):
        core=unary_union([c for c in P(g.buffer(-W)) if not c.buffer(-.12).is_empty])
        O=core.buffer(W+.01).intersection(g) if not core.is_empty else core
        L=[]
        for q in P(O.buffer(-W/2)) if not O.is_empty else []: L+=[LineString(r.coords) for r in [q.exterior,*q.interiors]]
        mid=middle(g,O)
        ink=unary_union([l.simplify(.06).buffer(W/2,quad_segs=3) for l in L+mid])
        # a middle line whose end stops just short of the next line is joined to it
        for l in mid:
            for e in (l.coords[0],l.coords[-1]):
                e=Point(e); near=sorted((q.distance(e),k) for k,q in enumerate(P(ink)) if q.distance(e)>.01)
                own=[q for q in P(ink) if q.distance(e)<=.01]; near=[(a,k) for a,k in near if a<1.1]
                if near:
                    q=P(ink)[near[0][1]]; t=q.interpolate(0) if q.is_empty else q.exterior.interpolate(q.exterior.project(e))
                    j=LineString([e,t])
                    if j.difference(g.buffer(.12)).length<.05: ink=ink.union(j.buffer(W/2,quad_segs=3)); joined[0]+=1
        ink=unary_union([p for p in P(ink) if p.area>.3]).simplify(.02)
        ink=unary_union([p for p in P(ink.difference(solid.buffer(.8))) if p.area>.3])
        # holes in the ink under .15 square px are blots, not rock
        ink=unary_union([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>.15]) for p in P(ink)])
        res.append((g,ink,sum(l.length for l in mid)))
    return res,tor,F
if __name__=='__main__':
    res,tor,F=build()
    t='<path id="cliff-faces" class="rm-f-rock" fill-rule="evenodd" data-layer="decorations" d="'+' '.join(d(g) for g,_,_ in res)+'"/>\n'
    for i,(g,k,_) in enumerate(res,1): t+=f'<path id="cliff-{i}" class="rm-f-ink" fill-rule="evenodd" data-layer="decorations" d="'+' '.join(d(p) for p in P(k))+'"/>\n'
    s=open('out/decor.svg').read(); s=re.sub(r'<path id="cliff-(?:\d+|faces)"[^>]*/>\n','',s)
    m=re.search(r'<g id="parradamo-tor"[^>]*?>\n?',s); s=s[:m.end()]+t+s[m.end():]; open('out/decor.svg','w').write(s)
    I=unary_union([k for _,k,_ in res]); e=tor.boundary
    print('joined',joined[0]); print(len(res),'gaps',len(t),'bytes; middle lines',round(sum(r[2] for r in res)),'px; ink on Tor floor',round(I.intersection(tor).area,1),'of',round(tor.area))
    G=unary_union([g for g,_,_ in res]).boundary
    r=G.difference(I.buffer(.3)); print('gap edge without a line',sorted([(round(q.length,1),[round(v,1) for v in q.bounds]) for q in getattr(r,'geoms',[r])],reverse=True)[:12])
