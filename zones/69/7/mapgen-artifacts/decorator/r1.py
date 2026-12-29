import re
P={'north':'M921,764 L930,762 L939,767 L941,773 L938,782 L929,785 L921,782 L917,772 Z',
'hall':'M930,900 L934,892 L941,889 L948,890 L954,902 L950,911 L940,912 L932,908 Z',
'southeast':'M1204,1208 L1208,1205 L1213,1205 L1217,1201 L1221,1204 L1222,1209 L1227,1210 L1228,1215 L1224,1218 L1218,1220 L1217,1226 L1213,1228 L1208,1224 L1208,1218 L1204,1214 Z'}
def smooth(d):
    p=[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',d)];n=len(p);o=f'M{p[0][0]},{p[0][1]}'
    for i in range(n):
        a,b,c,e=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
        o+=' C%.1f,%.1f %.1f,%.1f %d,%d'%(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(e[0]-b[0])/6,c[1]-(e[1]-b[1])/6,*c)
    return o+' Z'
P={k:smooth(d) for k,d in P.items()}
s=open('out/decor.svg').read()
s=re.sub(r'<path id="ice-pillar[^\n]*\n','',s)
new='\n'.join(f'<path id="ice-pillar-{k}" class="rm-f-paper rm-s-building" data-layer="landmarks" d="{d}"/>' for k,d in P.items())
s=re.sub(r'<use id="one-way-1"[^\n]*',lambda m:'<use id="one-way-1" data-layer="decorations" href="#rm-one-way" x="876.4" y="867.2" width="72.8" height="26"/>',s)
s=s.replace('<use id="one-way-1"',new+'\n<use id="one-way-1"')
open('out/decor.svg','w').write(s)
