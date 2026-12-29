s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("p.buffer(3).buffer(-3)","p.buffer(5).buffer(-5)")
i=s.index("W=full.union(");j=s.index("T=rnd(T.simplify(1.2))")
s=s[:i]+"""cuts=unary_union([LineString(c) for c in CUT])
W=unary_union([q for q in polys(full.difference(cuts.buffer(.05))) if not(q.contains(Point(700,930)) or q.contains(Point(1200,1050)))]+[q.buffer(.3) for q in(x72,x74,x70)])
MOUTH=[[(860,841),(873,843)],[(860,889),(873,893)],[(836,816),(846,816)],[(836,880),(846,880)],[(965,985),(967,997)],[(977,1010),(977,1022)],[(998,1136),(1008,1136)],[(1018,1126),(1030,1123)],[(998,1166),(1006,1165)],[(1018,1176),(1031,1174)],[(996,1200),(1006,1200)]]
T=W.buffer(.8).union(unary_union([LineString(c).buffer(4.5,cap_style=2) for c in MOUTH]))
T=T.difference(P.buffer(1.5)).difference(C2r.buffer(-2.5)).union(cuts.buffer(4,cap_style=2).intersection(full.buffer(.8)))
T=unary_union([q for q in polys(T.buffer(1).buffer(-2.5).buffer(1.5)) if q.area>90])
"""+s[j:]
open('scratch/build.py','w').write(s)
