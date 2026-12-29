s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("    m=lab==lab[int((pt[1]-oo[1])*kk),int((pt[0]-oo[0])*kk)]","    ii=nd.distance_transform_edt(lab==0,return_indices=True)[1];y,x=int((pt[1]-oo[1])*kk),int((pt[0]-oo[0])*kk)\n    m=lab==lab[ii[0][y,x],ii[1][y,x]]")
r("R=7.5\nop=full.buffer(-R).buffer(R)","""R=4
CUT=[[(770,787),(781,797)],[(808,946),(808,962)],[(905,1121),(905,1135)],[(1108,1016.5),(1119,1019)],[(1077,1254),(1087,1256)]]
op=unary_union([q.buffer(-R).buffer(R) for q in polys(full.difference(unary_union([LineString(c).buffer(.05) for c in CUT])))])""")
r("p.buffer(2).buffer(-2)","p.buffer(3).buffer(-3)")
r("(840,808,880,905)","(840,812.5,880,905)");r("(830,808,860,844)","(830,812.5,860,844)");r("(830,872,860,908)","(830,876.5,860,908)")
r("(968,1005,1004,1020)","(972.5,1005,1004,1020)");r("(1010,1112,1030,1209)","(1010,1112,1030,1203.5)");r("(990,1129,1010,1206)","(990,1132.5,1010,1203.5)")
r("T=W.difference(P.buffer(-1)).difference(C2r)","T=W.buffer(.8).difference(P.buffer(-2.5)).difference(C2r.buffer(-2.5))")
i=s.index("T=T.union(unary_union([q.buffer(2.2)");j=s.index("\n",i);s=s[:i]+s[j+1:]
r("q.buffer(.6).simplify(.8)","q.buffer(1).simplify(.8)")
open('scratch/build.py','w').write(s)
