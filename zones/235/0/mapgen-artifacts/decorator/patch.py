s=open('scratch/build.py').read()
def r(a,b,n=1):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("def pd(g):\n","def pd(g):\n    from shapely.geometry.polygon import orient\n")
r("for p in ps for r in [p.exterior,*p.interiors])","for p in map(orient,ps) for r in [p.exterior,*p.interiors])")
r("def fill(area,i,pts): poly(area,i,pts,G)","""ROOM={'shop-277':'floor-3','shop-283':'floor-4','shop-274':'floor-16','shop-280':'floor-17','shop-281':'floor-18','shop-284':'floor-19','shop-278':'floor-20','shop-282':'floor-21'}
ALLW=unary_union([LineString(v) for k,v in W.items() if k.startswith(('wall','ledge')) and k not in ('wall-5','wall-6','wall-8','wall-9','wall-11','wall-12')])
def fill(area,i,pts):
    g=Polygon(pts).buffer(0).difference(ALLW.buffer(1.6,cap_style='flat',join_style='mitre'))
    if i in ROOM: g=g.difference(LineString(W[ROOM[i]]).buffer(.8,cap_style='flat',join_style='mitre'))
    elif i.startswith('shop'): g=g.buffer(-1)
    g=unary_union([p for p in (g.geoms if g.geom_type!='Polygon' else [g]) if p.area>25])
    path(area,i,pd(g),G)""")
r("circ('firewater-circle','fountain.pool',813,1050,52,'rm-f-pond rm-s-water_edge')","circ('firewater-circle','fountain.pool',813,1050,56,'rm-f-pond')")
r("+[(560,1331),(626,1302),(700,1240)","+[(520,1350),(578,1365),(626,1330),(700,1250)")
a=s.index("strips=[");b=s.index("\n",a)
s=s[:a]+"""TER=[(1146,666),(1178,666),(1209,697),(1238,697),(1238,717),(1209,717)]
poly('residential-north','terrace.edge',TER,B,tag='polyline')
strips=[Polygon([(895,680),(1061,680),(1069,660),(1146,660),(1146,666)]+TER[1:]+[(1120,722),(1107,710),(1004,710),(992,722),(904,722)])]"""+s[b:]
r("(915,1070),(915,990),(945,960)","(900,1070),(900,985),(935,950)")
r("slots=Polygon([(650,1330),(745,1235),(775,1265),(680,1375)])","slots=Polygon()")
r("sr.difference(sub)","sr.difference(sub.union(can))")
r("g=clean(g,60)","g=clean(g,400)")
r("(1640,1160),(1640,1195)","(1632,1160),(1632,1195)")
open('scratch/build.py','w').write(s)
