s=open('scratch/make.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("add(o,'walls','rm-s-wall',line=LS(follow(52,[(735,810)","far((735,809),(727,812),(722,820),(715,827),(713,834),(718,842),(725,846),(733,843),(745,843),(757,842),(759,832))\n#add(o,'walls','rm-s-wall',line=LS(follow(52,[(735,810)")
r("fol(29,(1098,1279),(1120,1257),(1147,1257),","far(*follow(29,[(1098,1279),(1125,1258)],1.0),*follow(29,[(1148,1257),")
r("(1238,1230),(1217,1270))","(1238,1230),(1217,1270)],1.0))")
r("fol(52,(873,1343),(905,1318),","far((873,1344),(876,1338),(881,1334),*follow(52,[(889,1324),(905,1318),")
r("(928,1290),(950,1311))","(928,1290),(950,1311)],1.0))")
r("fol(37,(1136,979),(1098,1000),(1046,968),(1079,952),(1136,979))","""ring_=LS(follow(37,[(1136,979),(1098,1000),(1046,968),(1079,952),(1136,979)],1.0))
outer=min((LineString(h) for h in F.interiors),key=lambda h:h.distance(Point(1143,990)))
q=ring_.difference(outer.buffer(3.2)); q=linemerge(q) if q.geom_type=='MultiLineString' else q
q=max(getattr(q,'geoms',[q]),key=lambda g:g.length)
far(*q.coords)""")
# ends that nearly meet the floor's edge end on it
r("def led(area_","""def snap(pts,d=5):
    pts=[tuple(p) for p in pts]
    for i in (0,-1):
        p=Point(pts[i]); b=min(bound,key=lambda q:q.distance(p))
        if 0<b.distance(p)<=d:
            v=min(b.coords,key=lambda c:p.distance(Point(c)))
            if p.distance(Point(v))>d+1: v=b.interpolate(b.project(p)).coords[0]
            pts[i]=(round(v[0]),round(v[1]))
    return pts
def led(area_""")
r("    pts=[tuple(p) for p in pts]\n    add(area_","    pts=snap(pts)\n    add(area_")
r("def far(*pts): add(o,'walls','rm-s-wall',line=LS(pts))","def far(*pts): add(o,'walls','rm-s-wall',line=LS(snap(pts) if pts[0]!=pts[-1] else pts))")
open('scratch/make.py','w').write(s)
b=open('scratch/build.py').read()
b=b.replace("ext=Polygon(P.exterior)\n","ext=unary_union([Polygon(P.exterior),box(543,946.8,549.5,952.5)]).buffer(0)\n")
open('scratch/build.py','w').write(b)
