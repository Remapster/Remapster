s=open('scratch/draw.py').read()
s=s.replace("g=snap(g,1.5)","""g=snap(g,1.5)
# r1: ways that still read as shut, and the strips past two pits, 10 px between the wall lines
MORE=[[(748,850),(752,860),(752,870),(755,880)],[(727,935),(722,945),(720,957),(717,966)],[(848,1162),(860,1167),(872,1165)],[(890,1164),(903,1167),(911,1168)],[(958,1372),(969,1366),(980,1361)],
[(641,1029),(652,1029),(662,1030),(665,1036),(665,1048)],[(897,1049),(910,1050),(920,1049),(923,1040),(923,1030)]]
BAYS=[Polygon([(644,1040),(650,1034),(657,1034),(660,1037),(660,1043),(657,1047),(651,1049),(640,1050),(638,1042)]),
Polygon([(898,1026),(911,1026),(915,1034),(917,1037),(917,1042),(914,1044),(908,1044),(904,1041),(898,1036)])]
g=g.union(unary_union([LineString(w).buffer(5,quad_segs=2) for w in MORE])).difference(unary_union(BAYS))
g=max(g.geoms,key=lambda a:a.area) if g.geom_type!='Polygon' else g
g=snap(g.buffer(-1,join_style=2).buffer(1,join_style=2),.8)
nar=g.difference(g.buffer(-4.2).buffer(4.8))
print('narrow',[(tuple(round(v) for v in t.representative_point().coords[0]),round(t.area)) for t in getattr(nar,'geoms',[nar]) if t.area>12])""")
s=s.replace("holes=[octo(c) for c in PITS]","holes=[octo(c) for c in PITS[2:]]")
s=s.replace("for h,ar in zip(holes,['west-loop','great-glade','great-glade','middle-path']):","for h,ar,hid in zip(holes,['great-glade','middle-path'],['wall-3','wall-4']):")
s=s.replace("for x,y in h.exterior.coords],ar=ar)","for x,y in h.exterior.coords],ar=ar,id=hid)")
s=s.replace("        print('ledge',n,pts)","""        if n==1:
            i=pts.index((755,647)); pts[i:i+1]=[(758,647),(759,655)]
        print('ledge',n,pts)""")
open('scratch/draw.py','w').write(s)
