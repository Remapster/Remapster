import sys; sys.path.insert(0,'scratch')
from build import *
import collections
# --- pieces changed by hand before joining
c=L['18f58']; ledge={}
nest=[(660,1172),(658,1166),(652,1163),(648,1151),(652,1144),(655,1133),(660,1129),(668,1131),(675,1137),(685,1139),(690,1147),(689,1156),(685,1163),(676,1168)]
woe=[(617,522),(618,512)]; wow=[(588,512),(586,520)]
A=c[:c.index((617,522))]+W(*woe)                     # east side of the climb, from 5f43a's end
Bw=W(*wow)+c[c.index((586,520))+1:c.index((675,1164))]+W(*nest[::-1])+c[c.index((660,1172))+1:]
# way to Woh Gates, up to the zone line
L['18f58']=A+W((617,503),(621,484),(621,472),(616,454),(601,440),(588,435),(580,438),(567,440),(556,434),(549,424),(549,414))
L['18f58.1']=W((532,414),(532,423),(538,431),(544,441),(554,450),(568,457),(582,457),(587,464),(585,482),(591,497),(592,504))+Bw
ledge['ledge-t18f58']=W((588,512),(618,512))
# Dho
c=L['3b72e']; L['3b72e']=W((600,1760),(594,1760),(594,1768)) and W((613,1760),(612,1748),(618,1738),(621,1722),(614,1708),(612,1694),(614,1676),(609,1662),(599,1653),(585,1646),(569,1645),(547,1648),(540,1648))+c[2:]
c=L['af535']; L['af535']=c[:c.index((488,1680))+1]+W((506,1682),(528,1681),(540,1680),(551,1676),(569,1682),(580,1681),(594,1684),(597,1708),(600,1722),(600,1738),(595,1750),(595,1760))
ledge['ledge-t3b72e']=W((540,1648),(540,1680))
# Sih, Moh
c=L['e30b2']; L['e30b2']=c[:-2]+W((1553,1709)); L['1e8a7']=W((1571,1709))+c[:0]+L['1e8a7'][1:]
c=L['5dc12']; L['5dc12']=[p for p in c if p!=(1681,613)]
# the climbs in the middle
L['57022']=W((1108,1091),(1106,1133),(1098,1135),(1080,1134),(1051,1136),(1022,1134),(1012,1136),(1002,1143),(990,1150),(983,1156),(983,1162),(992,1166),(1010,1170),(1036,1171),(1051,1168))
L['8d92c'][0]=(1051.,1168.)
ledge['ledge-t57022']=W((1051,1136),(1051,1168))
i=L['8d92c'].index((1100,1217)); c=L['30997']; j=c.index((1132,1233)); L['30997']=c[:j+1]+W((1133,1217))+c[j+1:]
ledge['ledge-t5a176']=W((1100,1217),(1133,1217))
c=L['dfc6e']; j=c.index((971,944)); L['dfc6e']=c[:j+1]+W((988,944))+c[j+1:]
ledge['ledge-t104ca']=W((988,944),(988,977))
# river: north tunnel wall, west bank, south tunnel wall; east bank; its two ends in the rock
c=L['8fa58']; L['8fa58']=W((1158,885))+c
c=L['7d3e2']; L['7d3e2']=W((1158,885),(1161,897),(1168,909))+c[4:]
L['1d518']=W((1158,885),(1155,872),(1149,857),(1152,852),(1159,851),(1175,866),(1188,880),(1198,894),(1199,905))
L['95cd2']=W((1199,905),(1205,918),(1210,934),(1208,940),(1203,941),(1197,937),(1180,922),(1168,909))
yn=W((1188,880),(1199,882),(1210,887),(1218,888)); ys=W((1199,905),(1212,905),(1218,905))
L['yorcia.n']=yn; L['yorcia.s']=ys
for k in ('a0e5e','b9094','612ee','40bed','e47e6','e8fd5','104ca','5a176'): del L[k]
J="""5f43ae 18f58s;fa3ees bc06bs;3b72ee 185d2s;5126fe bc06be;185d2e 18c43s;9b758s e4889e;18c43e e30b2s;1e8a7e c37a0s;c37a0e cf4a6s
cf4a6e e3762e;e3762s 7e852s;c16c1e a8b3be;a8b3bs 6bfc6e;7e852e 6bfc6s;0f0a0s bebc5e;0f0a0e c16c1s;bebc5s f3242s;bfb6de 5dc12s;bfb6ds 04da3s
04da3e 8b3d9s;8b3d9e a7c77e;a7c77s 5f43as;d7577s 1b3cbs;d7577e 5e27bs;5e27be e2c2ds;e2c2de 74451s;74451e 187d8s;187d8e 1b3cbe;c540es 2471ds
c540ee 2471de;a7137s c0569s;a7137e 395d9e;c0569e 395d9s;7d3e2e 2e54ae;8fa58e dfc6ee;dfc6es 2e54as;70921s da311s;70921e da311e;8d92ce 57022s
cff93s 9afccs;cff93e 9afcce;99f9ae 99f9as;9f1d0s 191fae;9f1d0e 191fas;e4889s 9b758e;5126fs fa3eee;01c95s ae0aes;ae0aee 01c95e;18f58.1e af535s"""
T={}
def calm(c):
    "two points under 6 px apart become one, the ends stay"
    c=despike(c); i=1
    while i<len(c)-2:
        if math.dist(c[i],c[i+1])<6: c[i:i+2]=[((c[i][0]+c[i+1][0])//2,(c[i][1]+c[i+1][1])//2)]
        else: i+=1
    return c
# the south loop would cross the map's frame (y 1984): its lowest part is pressed together, at most 14 px
for k in ('185d2','6922d'): L[k]=[(x,float(round(1950+(y-1950)*.67)) if y>1950 else y) for x,y in L[k]]
for j in re.split(r'[;\n]',J):
    a,b=j.split()
    p,q=[L[t[:-1]][0 if t[-1]=='s' else -1] for t in (a,b)]
    e=[(float(round(x)),float(round(y))) for x,y in edge(p,q)] if math.dist(p,q)>8 else []
    if a=='70921s': e=W((965,980),(980,979),(988,977),(1002,974))
    # the gap goes on at the end of the first line and lands on the second one's end
    k=a[:-1]
    if math.dist(p,q)<=9:            # ends that nearly meet: one point between them, and no tiny hook before it
        m=(float(round((p[0]+q[0])/2)),float(round((p[1]+q[1])/2)))
        for t in (a,b):
            c=L[t[:-1]]; c=c if t[-1]=='e' else c[::-1]
            c=c[:-1]
            while len(c)>2 and math.dist(c[-1],m)<6: c=c[:-1]
            c=c+[m]; L[t[:-1]]=c if t[-1]=='e' else c[::-1]
        T[m]=1; continue
    if a[-1]=='s': L[k]=[q]+e[::-1]+L[k]
    else: L[k]=L[k]+e+[q]
    T[q]=1
# ledge ends and joints must stay points of the walls
keep=set(T)|{p for c in ledge.values() for p in c}|set(W((1158,885),(1168,909),(1188,880),(1199,905)))
walls={}
for k,c in L.items():
    c=[p for i,p in enumerate(c) if i==0 or p!=c[i-1]]
    if c[0]==c[-1]:                      # closed: start away from a needle
        n=max(range(1,len(c)-1),key=lambda i:math.dist(c[i],c[i-1])); c=c[n:-1]+c[:n+1]
    idx=[0]+[i for i in range(1,len(c)-1) if c[i] in keep]+[len(c)-1]
    out=[]
    for s,e in zip(idx,idx[1:]): out+=simp(calm(c[s:e+1]),1.6)[:-1]
    out.append(c[-1]); walls[k]=[(int(x),int(y)) for x,y in out]
close=dict(woh=[(532,414),(549,414)],dho=[(595,1760),(613,1760)],sih=[(1553,1709),(1571,1709)],moh=[(1740,570),(1741,586)],yorcia=[(1218,888),(1218,905)])
lines=[LineString(c) for c in [*walls.values(),*close.values()]]
faces=list(polygonize(unary_union(lines)))
river=Point(1180,900)
fl=[f for f in faces if f.representative_point() and f.intersection(M).area/f.area>.6 and not f.contains(river)]
F=unary_union(fl)
print('faces',len(faces),'floor',len(fl),F.geom_type,len(getattr(F,'geoms',[F])),[len(getattr(f,'interiors',())) for f in getattr(F,'geoms',[F])])
print('dangling',[k for k,c in walls.items() if not any(LineString(c).interpolate(.5,True).distance(f.boundary)<.01 for f in faces)])
print('ground outside floor',[(round(g.area),tuple(map(round,g.representative_point().coords[0]))) for g in getattr(M.difference(F.buffer(3)),'geoms',[]) if g.area>60])
print('floor off ground',[(round(g.area),tuple(map(round,g.representative_point().coords[0]))) for g in getattr(F.difference(M.buffer(2)),'geoms',[]) if g.area>40])
ctx=dict(
 woh=[(532,414),(549,414),(549,416),(551,404),(561,395),(573,392),(591,394),(605,388),(613,380),(612,362),(613,340),(608,328),(600,326),(595,331),(595,364),(597,373),(590,378),(571,378),(562,376),(546,388),(539,398),(532,408)],
 dho=[(595,1760),(613,1760),(613,1766),(603,1780),(586,1794),(576,1801),(560,1801),(549,1798),(546,1792),(551,1785),(563,1782),(583,1783),(590,1778),(594,1768)],
 sih=[(1553,1709),(1571,1709),(1571,1714),(1576,1720),(1599,1719),(1608,1721),(1622,1731),(1631,1743),(1636,1757),(1638,1772),(1647,1782),(1664,1782),(1680,1783),(1686,1788),(1684,1794),(1672,1801),(1656,1801),(1645,1794),(1630,1783),(1619,1769),(1619,1752),(1612,1742),(1601,1737),(1582,1736),(1567,1737),(1560,1728),(1554,1717)],
 moh=[(1740,570),(1748,569),(1749,562),(1746,553),(1747,540),(1757,522),(1766,514),(1777,504),(1798,502),(1812,505),(1813,512),(1808,519),(1795,521),(1777,521),(1768,526),(1765,532),(1766,545),(1764,562),(1766,573),(1757,580),(1741,586)],
 yorcia=[(1218,888),(1229,895),(1241,906),(1252,919),(1253,935),(1250,950),(1245,954),(1239,950),(1235,940),(1235,922),(1230,908),(1226,905),(1218,905)])
ctx['woh'].remove((549,416))
s=lambda c:'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in c)
def fpath(f): return ' '.join(s(r.coords[:-1])+' Z' for r in [f.exterior,*f.interiors])
names=dict(north='North Caverns',middle='Middle Caverns',south='South Caverns')
G=collections.defaultdict(list)
for n,f in enumerate(sorted(getattr(F,'geoms',[F]),key=lambda f:-f.area),1):
    G['caverns'].append(f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{fpath(f)}"/>'); 
for k,c in ctx.items():
    n+=1; G[k].append(f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="context" data-covered="no" d="{s(c)} Z"/>')
u=0
for k,c in walls.items():
    y=sum(p[1] for p in c)/len(c); g='north' if y<800 else 'middle' if y<1290 else 'south'
    if k.startswith('yorcia'): u+=1; i,g=f'wall-{u}','yorcia'
    else: i='wall-t'+k
    if k in('1d518','95cd2'): g='river'
    d=s(c[:-1])+' Z' if c[0]==c[-1] else s(c)
    G[g].append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d}"/>')
for k,c in ledge.items(): G['climbs'].append(f'<path id="{k}" class="rm-s-wall" data-layer="walls" d="{s(c)}"/>')
N=[('caverns','Cirdas Caverns'),('north','North Caverns'),('middle','Middle Caverns'),('south','South Caverns'),('climbs','Climbs'),('river','Underground River'),('woh','Way to Woh Gates'),('moh','Way to Moh Gates'),('dho','Way to Dho Gates'),('sih','Way to Sih Gates'),('yorcia','Way to Yorcia Weald')]
gid=lambda k:{'north':'caverns-north','middle':'caverns-middle','south':'caverns-south'}.get(k,k if k in('caverns','climbs','river') else 'way-'+k)
body='\n'.join(f'<g id="{gid(k)}" data-name="{n}">\n'+'\n'.join(G[k])+'\n</g>' for k,n in N)
t=open('drawing.svg').read(); open('out/drawing.svg','w').write(t.replace('</svg>',body+'\n</svg>'))
print({k:len(v) for k,v in G.items()},sum(map(len,walls.values())),'points')
