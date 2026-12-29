s=open('scratch/r1.py').read()
s=s.replace("s=open('out/decor.svg').read()","""def smooth(d):
    p=[tuple(map(int,q.split(','))) for q in re.findall(r'\\d+,\\d+',d)];n=len(p);o=f'M{p[0][0]},{p[0][1]}'
    for i in range(n):
        a,b,c,e=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
        o+=' C%.1f,%.1f %.1f,%.1f %d,%d'%(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(e[0]-b[0])/6,c[1]-(e[1]-b[1])/6,*c)
    return o+' Z'
P={k:smooth(d) for k,d in P.items()}
s=open('out/decor.svg').read()""",1).replace('x="873.4" y="866.8"','x="876.4" y="867.2"')
s=s.replace("M1204,1207 L1212,1205 L1216,1201 L1221,1203 L1222,1209 L1227,1210 L1228,1215 L1224,1218 L1218,1220 L1216,1228 L1211,1227 L1207,1222 L1208,1217 L1204,1213 Z","M1204,1208 L1208,1205 L1213,1205 L1217,1201 L1221,1204 L1222,1209 L1227,1210 L1228,1215 L1224,1218 L1218,1220 L1217,1226 L1213,1228 L1208,1224 L1208,1218 L1204,1214 Z")
open('scratch/r1.py','w').write(s)
