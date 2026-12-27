s=open('scratch/build.py').read()
def r(a,b,c=1):
    global s; assert a in s,a; s=s.replace(a,b)
r("# passages: straight necks","""# thin spikes of the two halls' rims go (W-07)
HB=unary_union([box(766,968,900,1210),box(900,1095,1016,1215),box(1150,830,1282,1022)])
o=P.buffer(-6,join_style=2).buffer(6,join_style=2)
P=unary_union([P.difference(HB),o.intersection(HB),bk0.intersection(P)]).buffer(0.6).buffer(-0.6)
P=max(polys(P),key=lambda p:p.area)
# passages: straight necks""")
# banks must be known before the opening, so their necks stay
i=s.index("bk=dict("); j=s.index("wall=P.boundary"); blk=s[i:j]; s=s[:i]+s[j:]
r("# --- outline\n","# --- outline\n"+blk+"bk0=unary_union(list(bk.values()))\n")
r("[box(829,1052,837,1126)]","") if "[box(829,1052,837,1126)]" in s else None
r("b1=box(829,1052,837,1126); b2=box(866,1148,924,1157)","b1=box(829,1064,837,1112); b2=box(872,1148,920,1157)")
r("add(hall(y.centroid.x),'wall',lay,'rm-s-wall'","add(hall(y.centroid.x),'wall',lay,'rm-s-water_edge'")
r("M829,1052 L837,1052 L837,1126 L829,1126 Z","M829,1064 L837,1064 L837,1112 L829,1112 Z")
r("M866,1148 L924,1148 L924,1157 L866,1157 Z","M872,1148 L920,1148 L920,1157 L872,1157 Z")
r("(1067,1109)]; X=[875,917]","(1064,1112)]; X=[872,920]")
open('scratch/build.py','w').write(s)
