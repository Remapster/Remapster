import json,re,math
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<!--gen-->.*?<!--/gen-->\n','',s,flags=re.S)
river=json.load(open('scratch/river.json'))
isl={
'islet-1':[(966,1316),(969,1313),(975,1316),(977,1320),(972,1325),(967,1323)],
'islet-2':[(1008,1341),(1013,1337),(1019,1340),(1020,1345),(1014,1349),(1009,1346)],
'islet-3':[(1023,1376),(1028,1371),(1034,1372),(1037,1379),(1034,1384),(1027,1386)],
'islet-4':[(1011,1398),(1015,1393),(1021,1390),(1024,1395),(1021,1403),(1015,1408),(1011,1404)],
'islet-5':[(1018,1442),(1023,1439),(1031,1443),(1035,1452),(1033,1459),(1026,1458),(1019,1451)],
'islet-6':[(1025,1503),(1030,1498),(1036,1502),(1034,1508),(1029,1510),(1025,1507)],
'islet-7':[(1012,1579),(1015,1573),(1021,1569),(1025,1573),(1022,1581),(1016,1586),(1012,1583)]}
P=lambda q:'M'+' L'.join(f'{x},{y}' for x,y in q)+' Z'
G={}
def add(a,x): G.setdefault(a,[]).append(x)
add('river-falls',f'<path id="water-river" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{river} {" ".join(P(q) for q in isl.values())}"/>')
for i,q in isl.items():
    a='river-falls' if q[0][1]<1470 else 'lower-gorge'
    add(a,f'<path id="{i}" data-layer="decorations" class="rm-s-decoration" data-unreached="1" d="{P(q)}"/>')
def st(i,a,n,x,y,w,h,ax,ay,k=1,layer='landmarks',tr=''):
    add(a,f'<use id="{i}" data-layer="{layer}" href="#rm-{n}" x="{x-ax*k:g}" y="{y-ay*k:g}" width="{w*k:g}" height="{h*k:g}"{tr}/>')
# mountain: the crater rock, foot across the rock's middle, as wide as the rock (1022-1225)
st('mountain','north-plateau','mountain',1124,866,120,80,60,78,1.1)
st('falls-1','river-falls','waterfall',992,1158,24,40,12,2)
st('falls-2','river-falls','waterfall',992,1222,24,40,12,2)
# throne dais at the cliff
add('west-camps' if 0 else 'east-camps','<path id="throne-dais" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1108,1226 L1138,1226 L1138,1242 L1108,1242 Z"/>')
add('east-camps','<path id="throne" data-layer="landmarks" class="rm-s-building" d="M1118,1226 L1118,1235 L1128,1235 L1128,1226"/>')
T=[(832,1249),(842,1316),(910,1395),(968,1445),(1100,1320),(1145,1320),(1088,1380),(1209,1375),(1080,1447),(1407,1115),(1475,1243)]
for n,(x,y) in enumerate(T,1):
    a='west-camps' if x<980 else 'east-camps' if x<1300 else 'east'
    k=[1,.95,1.05][n%3]
    st(f'tent-{n}',a,'hut',x,y+11,32,28,16,26,k)
for a,v in G.items():
    s,n=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'<!--gen-->'+'\n'.join(v)+'<!--/gen-->\n',s); assert n==1,a
open(p,'w').write(s)
