# high-hill stencils in place of hill and mountain; run from the sandbox
import re,json
from shapely.geometry import Polygon,LineString,MultiPoint,box
from shapely.ops import unary_union
from shapely.affinity import translate,scale
S=json.load(open('style/stencils.json'))
def flat(d):
    out=[]
    for sub in re.split(r'(?=M)',d):
        n=[float(v) for v in re.findall(r'-?\d+\.?\d*',sub)]
        out+=list(zip(n[::2],n[1::2]))
    return out
H={}
for v in (1,2,3):
    t=open(f'style/stencils/high-hill-{v}.svg').read()
    s=t[t.index('<symbol'):t.index('</symbol')]
    ax,ay=S[f'high-hill-{v}']['anchor_px']
    H[v]=translate(MultiPoint([p for d in re.findall(r' d="([^"]+)"',s) for p in flat(d)]).convex_hull,-ax,-ay)
D=open('drawing.svg').read(); C=open('out/decor.svg').read()
C=re.sub(r'<use id="(?:high-hill|hill|mountain)-\d+"[^>]*/>\n','',C)
obs=[]
for tag in re.findall(r'<path [^>]*>',D):
    d=re.search(r' d="([^"]+)"',tag)[1]; fl='rm-f-' in tag
    for r in re.split(r'(?=M)',d):
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',r)]
        if len(p)>1: obs.append(LineString(p).buffer(4))
        if fl and 'evenodd' not in tag and len(p)>2: obs.append(Polygon(p).buffer(0))
# floor-1 with its holes
f1=re.search(r'id="floor-1"[^>]*? d="([^"]+)"',D)[1]
R=[Polygon([tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',r)]).buffer(0) for r in f1.split('Z') if ',' in r]
obs.append(R[0].difference(unary_union(R[1:])))
for tag in re.findall(r'<path id="(?:water|pond)[^>]*>',C):
    for r in re.search(r' d="([^"]+)"',tag)[1].split('Z')[:1]:
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',r)]
        obs.append(Polygon(p).buffer(0).buffer(4))
for b in [(352,730,540,819),(1583,794,1705,824),(1063,803,1169,863),(1181,609,1307,677),(1466,994,1566,1062)]: obs.append(box(*b).buffer(5))
O=unary_union(obs)
# (middle x, foot y, variant) as the game map draws them, the large ones first
L=[(762,752,2),(882,656,2),(1312,800,2),(1665,1330,2),(1700,1284,3),(1390,1396,3),(1565,1512,3),(930,1378,3),(1120,782,3),(1002,694,3),
(1175,1194,3),(1590,1036,3),(900,1068,3),(1258,1022,3),(1355,1060,3),(1085,1090,3),(1425,962,3),(1000,1290,3),
(790,785,1),(915,690,1),(975,668,1),(1018,722,1),(1005,748,1),(1040,768,1),(1002,788,1),(782,828,1),(846,800,1),(650,872,1),(690,848,1),(690,920,1),
(848,898,1),(915,874,1),(970,902,1),(1040,948,1),(1050,980,1),(1030,1004,1),(1064,1020,1),(855,972,1),(815,1000,1),(930,1150,1),
(1010,1126,1),(1040,1112,1),(1058,1158,1),(985,1192,1),(975,1222,1),(1145,1160,1),(1170,1220,1),(1150,1250,1),(1290,1190,1),(1326,1200,1),(1288,1214,1),(1306,1284,1),
(1205,780,1),(1226,800,1),(1250,838,1),(1245,872,1),(1395,740,1),(1420,788,1),(1448,806,1),(1350,836,1),(1374,872,1),(1290,936,1),(1335,932,1),(1306,962,1),(1400,934,1),(1438,1002,1),
(1275,1058,1),(1335,1092,1),(1290,1104,1),(1310,1116,1),(1346,1134,1),
(1565,1000,1),(1604,976,1),(1532,1090,1),(1566,1090,1),(1560,1126,1),(1494,1152,1),(1518,1166,1),(1542,1172,1),
(1602,1264,1),(1666,1248,1),(1590,1366,1),(1358,1366,1),(1552,1484,1),(1586,1464,1),(1450,1544,1),(930,1318,1),(926,1410,1),(868,1448,1),(855,1474,1),(850,1498,1)]
SC={1:[1,.95,.9],2:[1,.95,.9],3:[1,.94,.9]}
done=[];lines={}
for n,(x,y,v) in enumerate(L,1):
    best=None
    for vv in ([v] if v==1 else [v,1]):
      for k in SC[vv][n%2:]+[.9]:
        g0=scale(H[vv],k,k,origin=(0,0))
        for dx in range(-26,27,2):
          for dy in range(-22,23,2):
            c=dx*dx+dy*dy+(300 if vv!=v else 0)+(1-k)*400
            if c>1100 or best and c>=best[0]: continue
            g=translate(g0,x+dx,y+dy)
            if g.intersects(O) or any(g.intersection(q).area>.05*min(g.area,q.area) for q in done): continue
            best=(c,x+dx,y+dy,vv,k,g)
    if not best: print('no room',(x,y,v)); continue
    c,X,Y,vv,k,g=best
    if c>250: print('moved',(x,y,v),(X,Y,vv,k))
    done.append(g)
    s=S[f'high-hill-{vv}'];(ax,ay),(w,h)=s['anchor_px'],s['size_px']
    a='coast' if Y>1240 else 'eastern-vale' if X>1230 and Y<1000 else 'meadows'
    lines.setdefault(a,[]).append((Y,f'<use id="high-hill-{n}" data-layer="decorations" href="#rm-high-hill-{vv}" x="{X-ax*k:g}" y="{round(Y-ay*k,1):g}" width="{w*k:g}" height="{round(h*k,1):g}"/>'))
for a,l in lines.items():
    i=C.index('</g>',C.index(f'<g id="{a}"')); C=C[:i]+''.join(t+'\n' for _,t in sorted(l))+C[i:]
open('out/decor.svg','w').write(C); print(len(done),'of',len(L))
