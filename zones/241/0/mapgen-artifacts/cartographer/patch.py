p='scratch/build.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# floors: ids of r0 stay, extra pieces are numbered after them
r("""    for p in (g.geoms if isinstance(g,MultiPolygon) else [g]):
        p=orient(p); fn[0]+=1
""","""    for k,p in enumerate(sorted(g.geoms,key=lambda q:-q.area) if isinstance(g,MultiPolygon) else [g]):
        if layer=='floor-L0' and a=='bomingo-round' and cls=='floor_built' and k: late.append((a,p,cls,layer)); continue
        p=orient(p); fn[0]+=1
""")
r("fn=[0]; wn=[0]","fn=[0]; wn=[0]; late=[]")
# covered ways
r("1026,1686 1011,1677 998,1677 986,1682 960,1690 930,1694 914,1691 896,1684 874,1661 864,1647 857,1624 846,1614 831,1609 806,1609 794,1600')",
"1026,1686 1011,1677 998,1677 986,1682 960,1690 930,1694 914,1691 896,1684 885,1672')\nr2+=W('guild-yards','t23286','885,1672 874,1661 864,1647 860,1635','trail')\nr2+=W('guild-yards','t555a4','860,1635 857,1624 846,1614 831,1609 806,1609 794,1600')")
r("W('bomingo-round','t6f8fb',H2[:i+1]);","m=H2.index((1071,1420)); W('bomingo-round','t6f8fb',H2[:m+1]); W('bomingo-round','t2c2cb',H2[m:i+1],'trail');")
r("W('guild-yards','tec67b',H3[i:j+1]); W('bomingo-round','t49952',H3[j:])",
"""a,b=H3.index((893,1625)),H3.index((906,1655)); W('guild-yards','tec67b',H3[i:a+1]); W('guild-yards','t41c7b',H3[a:b+1],'trail'); W('guild-yards','tf60e3',H3[b:j+1])
a,b=H3.index((1081,1470)),H3.index((1036,1453)); W('bomingo-round','t49952',H3[j:a+1]); W('bomingo-round','te340c',H3[a:b+1],'trail'); W('bomingo-round','t72384',H3[b:])
cov=[('bomingo-round',Polygon(P('1071,1420 1086,1435 1093,1442 1102,1456 1090,1463 1081,1470 1065,1457 1036,1453 1048,1445 1064,1431'))),('guild-yards',Polygon(P('893,1625 906,1655 893,1659 885,1672 874,1661 864,1647 860,1635 880,1635')))]""")
r("unary_union([H1,Polygon(H2),Polygon(H3)])","unary_union([H1,Polygon(H2),Polygon(H3)]+[c for _,c in cov])")
# canal
r("C2=P('974,1310 997,1310 997,1323 986,1320 974,1319'); C3=P('949,1389 960,1392 972,1394 972,1413 949,1413')","C2=P('974,1319 974,1310 997,1310 997,1327 986,1321'); C3=P('949,1386 949,1413 972,1413 972,1395 960,1393')")
r("    W('bomingo-round',i,c,B,True); street","    W('bomingo-round',i,c if c is C1 else c[:4],B,c is C1); street")
# ways past the exits
r("619,0" if 0 else "627,1461 589,1451 576,1451 538,1461 512,1461 512,1483 538,1483 576,1474 589,1474 627,1483","627,1461 610,1457 610,1479 627,1483")
r("1430,1269 1470,1269 1470,1291 1430,1291","1430,1269 1489,1269 1508,1250 1524,1266 1499,1291 1430,1291")
r("s=open('drawing.svg').read()","for a,c in cov: F(a,c,'paper','floor-L0')\nfor a,p,c,l in late: late=[]; F('guild-yards' if p.centroid.y>1470 else a,p,c,l)\ns=open('drawing.svg').read()")
open(p,'w').write(s)
