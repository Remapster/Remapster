import json
st=json.load(open('style/stencils.json'))
G={'north-hall':[], 'main-hall':[], 'round-chamber':[]}
n={}
def line(g,x1,y1,x2,y2):
    n['s']=n.get('s',0)+1
    G[g].append(f'<path id="stair-{n["s"]}" data-layer="stairs" class="rm-s-stair" d="M{x1},{y1} L{x2},{y2}"/>')
for y in range(823,938,6): line('main-hall',950,y,971,y)
for x,y in ((1161,763),(1166,763),(1171,759),(1176,752)): line('north-hall',x,741,x,y)
for x,y in ((745,1008),(750,999),(755,997),(760,997)): line('main-hall',x,y,x,1019)
def sten(g,s,x,y,k=1,flip=0):
    n[s]=n.get(s,0)+1
    w,h=st[s]['size_px'];a,b=st[s]['anchor_px'];r=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if flip else ''
    G[g].append(f'<use id="{s}.{n[s]}" data-layer="decorations" href="#rm-{s}" x="{r(x-a*k)}" y="{r(y-b*k)}" width="{r(w*k)}" height="{r(h*k)}"{t}/>')
for a in (('north-hall','tree',996,732),('north-hall','tree',1052,677,1,1),('north-hall','bush-3',1082,686,.95),
 ('main-hall','tree',860,1054,1.05),('main-hall','bush-3',948,1097),('main-hall','tree',828,1153,1,1),('main-hall','bush-3',866,1144,.95,1),
 ('main-hall','tree',850,1226,.92),('main-hall','tree',887,1267,.9,1),('main-hall','tree',930,1257,1.05),
 ('round-chamber','tree',1124,1373,.95,1),('round-chamber','bush-3',1188,1354,1.05),('round-chamber','bush-3',1182,1393,.95,1)): sten(*a)
ob=[('n','1152,1226 1161,1238 1156,1251 1148,1251 1143,1238',(1152,1238)),
('ne','1224,1256 1222,1271 1212,1281 1206,1274 1201,1270 1208,1258',(1215,1265)),
('e','1254,1328 1241,1337 1230,1333 1229,1323 1241,1319',(1241,1328)),
('s','1152,1430 1143,1416 1148,1405 1156,1405 1161,1416',(1152,1417)),
('sw','1080,1400 1082,1384 1092,1375 1098,1382 1104,1387 1096,1398',(1090,1390)),
('w','1050,1328 1064,1319 1075,1323 1075,1333 1064,1337',(1064,1328))]
for i,p,c in ob:
    G['round-chamber'].append(f'<polygon id="obelisk-{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" points="{p}"/>')
s=open('decor.svg').read()
for g,l in G.items():
    i=s.index(f'<g id="{g}"'); j=s.index('</g>',i)
    s=s[:j]+'\n'.join(l)+'\n'+s[j:]
open('out/decor.svg','w').write(s)
