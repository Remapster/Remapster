p='scratch/draw.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("838,1273 831,1278 824,1277 816,1273 810,1278 794,1279","838,1273 831,1276 814,1274 806,1277 794,1279")
r("812,1280 822,1280 828,1285 830,1294 826,1304 818,1310 760,1340 750,1344 742,1344 734,1327 738,1317 746,1311","813,1281 822,1281 829,1285 831,1295 827,1305 819,1311 761,1342 750,1344 742,1344 734,1327 737,1318 745,1311")
r("1219,951 1227,955 1224,962","1220,947 1228,952 1224,962")
r("def fl(a,cls,g,lay='floor-L0'):","def fl(a,cls,g,lay='floor-L0',x=''):")
r("areas[a].append(F%(f'floor-{n}',cls,lay,d(g)))","areas[a].append((F%(f'floor-{n}',cls,lay,d(g))).replace(' d=',x+' d='))")
r("q.difference(U) ,'context')","q.difference(U),'context',' data-covered=\"yes\"' if c=='f' and a=='west-shore' else '')")
r("head=open(","""for i,(a,c,t) in enumerate([('west-shore','rm-s-wall','814,1274 813,1267 815,1261 819,1258 825,1257'),('west-shore','rm-s-wall','836,1249 842,1253 845,1259 842,1267'),('wreck','rm-s-wall_built','773,1316 780,1332')]): wl(a,c,LineString(P(t)),f'ledge-{i+1}')
head=open(""")
open(p,'w').write(s)
