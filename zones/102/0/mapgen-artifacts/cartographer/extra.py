EXT={(1241,728):(1240,723),(839,935):(845,937),(984,965):(979,965),(1497,1240):(1496,1235),(857,1336):(856,1331),(453,541):(452,531),(763,669):(764,661),(919,1274):(915,1274),(1091,1243):(1100,1243),(1051,995):(1052,1004),(773,1123):(773,1132),(1523,807):(1548,812),(632,1189):(627,1189),(891,1411):(890,1420),(1433,1399):(1431,1421),(571,1123):(572,1134)}
rock=unary_union([LineString(r.exterior.coords) for r in [outer]+R])
def reach_wall(p):
    'a ledge that runs on to the rock ends on a point of its line'
    q=Point(EXT[p]); c=rock.interpolate(rock.project(q)); return (round(c.x),round(c.y))
def chain(*ids):
    """ledges on the open ground, each running on to the start of the next"""
    from math import dist
    S=[max(D[i],key=len) for i in ids]
    out=[]
    for k,s in enumerate(S):
        s=list(s)
        if k==0:
            if len(S)>1:
                f=min(dist(s[-1],S[1][0]),dist(s[-1],S[1][-1])); r=min(dist(s[0],S[1][0]),dist(s[0],S[1][-1]))
                if r<f: s=s[::-1]
        elif dist(s[-1],out[-1][-1])<dist(s[0],out[-1][-1]): s=s[::-1]
        out.append(s)
    for k,s in enumerate(out):
        p=s+([out[k+1][0]] if k+1<len(out) else [])
        if k==0 and s[0] in EXT: p=[reach_wall(s[0])]+p
        if k==len(out)-1 and s[-1] in EXT: p=p+[reach_wall(s[-1])]
        wall('ledges','ledge-t'+ids[k],p,t=1.2)
chain('84c0d','31231','7bcef','537f4','2a49e','fb0a2','67660','afa7d','44d5b','25f94')
chain('a23ac','a8aff','4c4fc','4a943','3a3d2')
chain('ed209','21a2f','cf636','ee2ab','dd5e1','121da','4f1eb')
chain('51f62','f8111','13c0d','7b3e7','85791','2b204')
chain('0b31e')
chain('cabbc','47db0','c57a4','c9717')
chain('4b39c','ae128')
chain('c8264','2fe15','14f45','d70d1','b99a6','901f9','24214','2da80','73135','ec92f','bcce2','a019e','c9bba')
wall('ledges','ledge-t4f9d4',P('570,1106 569,1116 571,1123')+[reach_wall((571,1123))])
chain('599f0','83707','b4ea8','1d561','d4c01','dd7b3','bd7c9','1178f','f7159','bdc05','6dbb7','d84a2','36e71','8f8e2')
chain('a9421','edf9b','75c07','322de')
chain('0554a','317de','4e05e','6d17f','6fe06','aa4ee')
chain('bbfd1','3abe3','0a6ca')
chain('6bdb3','df035','9ca9b')
chain('865c9','2f312','c6e80','1f01f')
chain('04eb6','3fbb9')
