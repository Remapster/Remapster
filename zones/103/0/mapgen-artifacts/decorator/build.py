import re,json,subprocess
from shapely.geometry import LineString
from shapely.ops import unary_union
d=open('drawing.svg').read()
def P(i):
    m=re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,d)[1]
    return [tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m)]
def D(pts): return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in pts)+' Z'
def dd(pts):
    o=[]
    for p in pts:
        if not o or o[-1]!=p:o.append(p)
    return o
w113=P('wall-113'); w113=w113[w113.index((658,1165)):]
w114=P('wall-114'); w114=w114[:w114.index((1166,1197))+1]
sea=[(0,1470)]+P('wall-129')[::-1]+w113[::-1]+P('wall-101')+P('wall-115')[::-1]+P('wall-128')+P('wall-t4d414')[::-1]+P('wall-102')+w114[::-1]+P('wall-130')+[(1376,2048),(0,2048)]
west=P('wall-t0ebb9')[::-1]+P('wall-112')+P('wall-t74c54')[::-1]+[(0,1054),(0,737)]
W=lambda i,p:'<path id="%s" class="rm-f-water" data-layer="water" d="%s"/>'%(i,D(dd(p)))
def road(i,lines,w=5):
    g=unary_union([LineString(l).buffer(w/2,cap_style=2,join_style=2) for l in lines]).simplify(.4)
    gs=getattr(g,'geoms',[g])
    return '<path id="%s" class="rm-f-road" fill-rule="evenodd" data-layer="decorations" d="%s"/>'%(i,' '.join('M'+' L'.join('%.1f,%.1f'%p for p in list(r.coords)[:-1])+' Z' for q in gs for r in [q.exterior,*q.interiors]))
main=[(979,946),(992,944),(1006,947),(1020,943),(1034,945),(1044,941),(1056,944),(1070,946),(1086,943),(1100,946),(1104,962),(1110,972),(1130,976),(1137,964),(1143,946),(1152,943),(1172,944),(1186,943),(1198,938),(1204,920),(1212,913),(1226,914),(1240,911),(1256,913),(1274,912),(1290,908),(1298,888),(1308,881),(1324,879),(1340,882),(1356,874),(1364,854),(1376,848),(1390,846),(1402,850),(1414,847),(1424,849),(1430,846)]
south=[(980,946),(976,956),(974,972),(976,990),(972,1008),(976,1022),(976,1040),(912,1040),(912,1058),(916,1072),(916,1086)]
se=[(1300,1070),(1328,1076),(1344,1072),(1364,1069),(1384,1074),(1392,1082),(1392,1100)]
kon=[(1556,1198),(1574,1202),(1584,1210),(1585,1226),(1600,1232),(1614,1236),(1616,1248),(1618,1260)]
def palm(i,x,y,s=1,m=0,n='palm',W0=48,H0=52,ax=24,ay=50):
    t=' transform="translate(%g 0) scale(-1 1)"'%(2*x) if m else ''
    return '<use id="%s" href="#rm-%s" data-layer="decorations" x="%g" y="%g" width="%g" height="%g"%s/>'%(i,n,round(x-ax*s,1),round(y-ay*s,1),round(W0*s,1),round(H0*s,1),t)
G=[('nw',[(552,834),(524,852),(562,866)]),('north',[(804,909),(784,934),(824,938)]),('whitebone',[(714,1086),(738,1106)]),('selbina',[(966,1050),(938,1060),(996,1057)]),('oasis',[(1118,932),(1130,962)]),('southeast',[(1254,1008),(1267,1038),(1251,1064)]),('north-east',[(1262,784),(1297,780),(1280,814)])]
pal=[]
for n,ps in G:
    for k,(x,y) in enumerate(ps): pal.append((y,palm('palm-%s-%d'%(n,k+1),x,y,[1,.92,1.07][k] if n not in('southeast','north-east') else [.95,.92,1][k],k%2)))
dune=[road('road-dunes',[main,south,se]),
 '<path id="outpost-house" class="rm-f-paper rm-s-building" data-layer="landmarks" d="M970,930 L978,937 L969,946 L962,939 Z"/>',
 '<path id="outpost-tower" class="rm-f-paper rm-s-detail" data-layer="landmarks" d="M971,951 L975,955 L971,959 L967,955 Z"/>',
 '<path id="wreck" class="rm-f-paper rm-s-decoration" data-layer="decorations" d="M1048,1148 L1052,1143 L1060,1140 L1058,1145 L1053,1148 Z"/>',
 *['<path id="dune-arc-%d" class="rm-s-decoration" data-layer="decorations" d="%s"/>'%(i+1,p) for i,p in enumerate(['M532,896 Q546,882 566,886','M542,908 Q564,888 591,904','M530,934 Q542,914 557,929'])]]+[p for _,p in sorted(pal)]
s=open('scratch/empty.svg').read()
for g,els in {'coast':[W('sea-zafmlug',sea),W('sea-west',west)],'dunes':dune,'konschtat-side':[road('road-konschtat',[kon])]}.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m[1]+'\n'.join(els)+'\n',s); assert n==1
open('out/decor.svg','w').write(s)
L=json.load(open('out/labels.json')); L['labels']=[l for l in L['labels'] if l['type']=='exit']; B={l['id'][-4:]:l for l in L['labels']}
def ex(k,off,gap,ln,**kw):
    l=B[k]; l['label'].update(offset=off,**kw.get('lab',{})); l['arrow'].update(gap=gap,length=ln,angle=kw.get('angle',l['arrow']['angle']))
    if 'at' in kw:l['anchor']['map']=kw['at']
ex('z2v2',[0,-142],44,80); ex('z2v0',[0,132],42,80)
ex('z2v6',[128,10],36,80,lab={'wrap':160})
ex('z2v4',[-8,19],7,28,angle=135.0,at=[882,1172],lab={'align':'left','valign':'middle'})
L['labels']+=[
 {'id':'place.outpost','type':'building','anchor':{'map':[969,938]},'label':{'text':'Outpost','offset':[-38,-208],'align':'center','valign':'middle'},'leader':{'points':[[0,-46],[-38,-84]],'shape':'straight','attach':'bottom','start':'none'},'note':'gamemap: printed at (931, 730)'},
 {'id':'region.whitebone','type':'region','anchor':{'map':[690,1110]},'label':{'text':'Whitebone\nSands','offset':[-95,45],'align':'right','valign':'middle'},'note':'gamemap: printed at (640, 1163); moved west onto the bare land, as there it crosses the cliff and the tunnel'},
 {'id':'region.siren','type':'region','anchor':{'map':[1105,1120]},'label':{'text':'Siren\nSands','offset':[10,1],'align':'center','valign':'middle'},'note':'gamemap: printed at (1153, 1163); moved west onto the sand, as there it crosses the cliff and the tunnel'},
 {'id':'water.zafmlug','type':'water_name','anchor':{'map':[776,1536]},'label':{'text':'Sea\nof\nZafmlug','offset':[0,0],'align':'center','valign':'middle'},'note':'gamemap: printed at (776, 1585); moved up to lie between two grid lines'}]
json.dump(L,open('out/labels.json','w'),indent=1)
