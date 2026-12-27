B=mainf.boundary; V=[tuple(map(round,p)) for p in mainf.exterior.coords]
isl=max(mh,key=lambda h:h[0]*(abs(h[1].x-1008)<6))[2]
def near(p,g=B): q=nearest_points(g,Point(p))[0]; return (round(q.x),round(q.y))
def led(i,c,cls='rm-s-wall'): els.append(('main-field',f'<path id="{i}" class="{cls}" data-layer="walls" d="{pts(c)}"/>'))
led('ledge-1',[(1005,812),(1007,820),(1013,829),(1014,836),near((1015,842),isl.exterior)])
led('ledge-2',[near((1015,886),isl.exterior),(1014,895),(1010,900),(1002,904),(990,904),(978,909),(968,915),(960,918),near((950,920))])
led('ledge-ta2e8c',[near((903,979)),(906,988),(907,997),(913,1008),(918,1019),(919,1028),(924,1036),(931,1042),(937,1049),(939,1057),(942,1065),(946,1072)])
led('ledge-3',[(1136,843),(1143,850),(1152,853),near((1165,857))])
led('ledge-4',[near((1108,775)),(1112,776),(1117,778),(1125,778),(1129,776),near((1133,775))])
big=max(mh,key=lambda h:h[0]*(abs(h[1].x-1039)<6))[2]
led('ledge-5',[near((1080,945),big.exterior),(1084,944),(1091,945)])
led('ledge-6',[near((1077,973),big.exterior),(1082,973),(1087,976),(1090,977)])
els.append(('main-field','<path id="wall-t3c58b" class="rm-s-wall_built" data-layer="walls" d="M862,1070 L872,1070 L872,1083 L862,1083 Z"/>'))
# coast
land=ni.binary_opening((Hs>-5.5),disk(6)); box=(px>960.5)&(px<1215.5)&(py>1150)&(py<1275)
C=contours(land&box&(np.where(np.isnan(H),0,1)>0))
def side(x0,x1,a,b):
    # rock foot against the sea: for each step the boundary run from a to b
    g=max(getattr(C,'geoms',[C]),key=lambda q:Polygon(q.exterior).intersection(Point(b).buffer(12)).area).exterior
    da,db=sorted((g.project(Point(a)),g.project(Point(b)))); from shapely.ops import substring
    s1=substring(g,da,db); 
    if s1.length>g.length/2:
        s1=LineString(list(substring(g,db,g.length).coords)+list(substring(g,0,da).coords)[1:])
    c=np.array([(p.x,p.y) for p in (s1.interpolate(t) for t in np.arange(0,s1.length,.5))]); c=ni.gaussian_filter1d(c,3,axis=0,mode='nearest')
    q=ip(LineString(c).simplify(.8).coords)
    return q if math.dist(q[0],a)<math.dist(q[-1],a) else q[::-1]
va=min(V,key=lambda p:math.dist(p,(1046,1163))); vb=min(V,key=lambda p:math.dist(p,(1129,1191)))
w=side(0,0,va,(961,1267)); e=side(0,0,vb,(1215,1234)); print('coast',va,vb,w,e)
W2=[(948,1302),(936,1330),(918,1372),(880,1432),(830,1478),(776,1494),(762,1442),(744,1400),(736,1345),(690,1308),(636,1284),(590,1262),(584,1190),(572,1145),(556,1126),(530,1112),(514,1072),(504,1035),(492,985),(486,940),(472,906),(456,880),(448,856),(430,838),(410,806),(396,790),(398,752),(386,720),(388,690),(374,666),(354,642),(354,622),(370,595),(384,566),(402,556),(412,530),(410,495),(416,455)]
E2=[(1228,1236),(1250,1226),(1266,1208),(1276,1184),(1292,1152),(1314,1139),(1335,1114),(1365,1096),(1396,1078),(1430,1080),(1450,1060),(1456,1044),(1490,1022),(1494,990),(1512,960),(1530,920),(1545,870),(1556,848),(1566,815),(1590,780),(1612,765),(1660,762),(1710,764),(1745,748),(1770,740)]
def coast(i,c): els.append(('coast',f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{pts(ip(c))}"/>'))
coast('auto',[va]+w[1:]); coast('auto',[w[-1]]+W2); coast('auto',[vb]+e[1:]); coast('auto',[e[-1]]+E2)
