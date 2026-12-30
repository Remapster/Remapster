s=open('scratch/make.py').read()
s=s.replace("W=.5\n","W=.4\n")
a=s.index('def centre'); b=s.index('grp={}')
s=s[:a]+'''def centre(poly,w):
    """single line where the rock is narrower than w; a short wide spot in a narrow band stays single"""
    wide=poly.buffer(-w/2).buffer(w/2+.02).intersection(poly)
    wide=unary_union([p for p in gs(wide) if p.area>2.0])
    pts=[]
    for r in [poly.exterior,*poly.interiors]:
        pts+=[r.interpolate(t).coords[0] for t in np.arange(0,r.length,.06)]
    pts=np.array(pts)+np.random.default_rng(0).normal(0,1e-6,(len(pts),2)); vo=Voronoi(pts); seg=[]
    pp=prep(poly); 
    for (a,b),(i,j) in zip(vo.ridge_points,vo.ridge_vertices):
        if i<0 or j<0: continue
        s=vo.vertices[i]; t=vo.vertices[j]
        g=np.hypot(*(pts[a]-pts[b])); r=np.hypot(*(s-pts[a]))
        if r>.8 or g<1.4*r or g<.12: continue
        l=LineString([s,t])
        if l.length<1 and pp.contains(l): seg.append(l)
    nl=unary_union(seg).difference(wide.buffer(-W/2))
    nl=linemerge(nl) if nl.geom_type=='MultiLineString' else nl
    nl=unary_union([l.simplify(.08) for l in getattr(nl,'geoms',[nl]) if l.length>.3])
    return wide,nl
'''+s[b:]
s=s.replace("def lines(p,w=1.0)","def lines(p,w=.8)")
s=s.replace("g=a.union(b).buffer(.03).buffer(-.03)","g=a.union(b).buffer(.1).buffer(-.1)")
s=s.replace("we=we.buffer(.01).buffer(-.01)\n","")
open('scratch/make.py','w').write(s)
