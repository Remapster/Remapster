import json
g=json.load(open('walkable.geojson'))
R=[('D6',493,744,566,825),('E7',578,805,734,955),('G7',805,802,957,923),('J6',1253,709,1339,800),('I7a',1072,814,1138,880),('J7',1232,845,1298,913),('K6',1421,778,1489,850),('K7',1382,866,1426,913),('I7b',1106,909,1139,946),('M7',1582,878,1681,1010),('E8',654,973,690,1044),('F8',778,1033,827,1086),('M9',1614,1093,1694,1171),('D8',452,966,539,1044),('C9',364,1125,446,1208),('C10',416,1284,474,1336)]
def pts(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for x in c: yield from pts(x)
print(g.get('properties'),g['features'][0]['properties'])
for f in g['features']:
    P=list(pts(f['geometry']['coordinates'])); xs=[p[0] for p in P]; ys=[p[1] for p in P]
    b=(min(xs),min(ys),max(xs),max(ys))
    for r in R:
        if b[0]<r[3] and b[2]>r[1] and b[1]<r[4] and b[3]>r[2]: print(r[0],[round(v) for v in b],f['properties'])
