import re,json
d=open('drawing.svg').read()
P=lambda i: re.search(r'id="%s"[^>]* d="([^"]+)"'%i,d).group(1)
pts=lambda i: re.findall(r'[\d.]+,[\d.]+',P(i))
L=lambda a:' L'.join(a)
w4,w5=pts('wall-4'),pts('wall-5')
sea='M0,0 L2048,0 L2048,150 L'+L(w4)+' L880,2048 L0,2048 Z '+' '.join(P('wall-%d'%i) for i in(1,2,3))
bay='M'+L(w5)+' L2048,1420 L2048,2048 L1040,2048 Z'
SZ={'hill':((36,34),(18,32)),'mountain':((120,80),(60,78)),'hut':((32,28),(16,26))}
def st(k,i,x,y,s=1,m=0,layer='decorations'):
    (w,h),(ax,ay)=SZ[k]
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    return f'<use id="{i}" data-layer="{layer}" href="#rm-{k}" x="{x-ax*s:g}" y="{y-ay*s:g}" width="{w*s:g}" height="{h*s:g}"{t}/>'
def hills(pre,a):   # apex positions, read off the game map
    a=sorted(a,key=lambda p:p[1]); S=(1,.94,1.06,.92,1.04)
    return '\n'.join(st('hill',f'{pre}-{n+1}',x,y+30,S[n%5],n%3==1) for n,(x,y) in enumerate(a))
def woods(pre,a):   # outline of each group, read off the game map
    return '\n'.join(f'<path id="{pre}-{n+1}" data-layer="decorations" class="rm-s-wood" data-tree="tree" d="M{" L".join(p.split())} Z"/>' for n,p in enumerate(a))
isl=["686,606 704,590 728,580 748,584 762,600 786,622 768,632 738,632 700,628",
"738,696 750,672 762,654 778,646 796,664 814,688 814,702 780,704 744,704",
"614,718 632,696 652,672 670,672 684,684 680,704 660,732 626,734",
"830,726 844,740 848,764 836,772 824,764",
"842,798 868,798 886,816 884,836 866,838 852,824",
"696,774 710,764 716,780 714,800 700,802 690,790"]
main=["932,926 946,908 960,906 980,928 968,942 940,940",
"964,962 984,940 1002,960 996,978 972,976",
"996,1000 1012,988 1040,972 1056,988 1054,1010 1012,1012",
"984,1062 1004,1042 1030,1030 1052,1044 1086,1076 1066,1086 1000,1084",
"1118,1024 1132,1016 1160,1016 1166,1032 1136,1046 1120,1042",
"1226,936 1244,930 1272,936 1292,940 1290,964 1230,964",
"1272,1042 1292,1022 1318,1016 1344,1024 1374,1054 1352,1066 1286,1064",
"1072,1140 1096,1122 1138,1102 1154,1120 1138,1150 1112,1164 1078,1166",
"1156,1152 1172,1130 1194,1154 1180,1164 1160,1164",
"926,1164 946,1148 974,1132 990,1150 984,1172 944,1172",
"956,1238 972,1206 992,1192 1012,1208 1034,1244 1010,1246",
"900,1330 930,1300 956,1280 980,1292 996,1312 990,1332 940,1338",
"1056,1306 1070,1284 1088,1286 1122,1288 1144,1308 1142,1326 1108,1330 1068,1326",
"1088,1240 1114,1224 1136,1236 1128,1256 1094,1262",
"1138,1270 1168,1240 1192,1222 1220,1230 1238,1254 1230,1276 1180,1280",
"1160,1336 1176,1320 1206,1306 1222,1322 1218,1342 1176,1344",
"1100,1396 1118,1360 1140,1342 1162,1366 1162,1384 1128,1396",
"1224,1382 1242,1342 1264,1328 1286,1346 1306,1378 1276,1386",
"1364,1238 1380,1220 1414,1200 1432,1222 1424,1240 1384,1244",
"928,1398 956,1382 980,1368 1004,1384 1026,1400 996,1406 944,1406",
"846,1442 866,1428 892,1408 912,1428 906,1446 862,1448",
"1002,1458 1022,1432 1046,1410 1074,1436 1092,1452 1092,1474 1026,1478",
"916,1492 936,1452 958,1438 980,1456 998,1490 964,1492",
"792,1524 806,1496 836,1474 858,1482 878,1526 850,1530"]
k=.9; AX,AY=778,768
ARROW=f'<use id="drop-islet" data-layer="decorations" href="#rm-one-way" x="{AX-44*k:g}" y="{AY-21*k:g}" width="{112*k:g}" height="{40*k:g}" transform="rotate(200 {AX} {AY})"/>'
g={
'coast':f'<path id="water-sea" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{sea}"/>\n<path id="water-south-bay" data-layer="water" class="rm-f-water" d="{bay}"/>',
'tandjana-islet':'<path id="water-pool" data-layer="water" class="rm-f-pond" d="M742,778 L745,772 L751,769 L758,770 L763,774 L764,781 L765,788 L758,792 L747,793 L742,790 Z"/>\n<path id="pool-shore" data-layer="water" class="rm-s-water_edge" d="M742,778 L745,772 L751,769 L758,770 L763,774 L764,781"/>\n'+woods('thicket-i',isl)+'\n'+ARROW,
'bhaflau-valley':'\n'.join([st('mountain','mountain-1',1190,1098),st('mountain','mountain-2',1258,1156,1.06),st('mountain','mountain-3',1368,1160,1,1),st('mountain','mountain-4',1322,1304,1.04),st('hut','camp-tent',1021,1350,1,0,'landmarks'),woods('thicket-m',main)])}
s=open('decor.svg').read()
for k,v in g.items(): s=re.sub(r'(<g id="%s"[^>]*>\n).*?(?=</g>)'%k,lambda m:m.group(1)+v+'\n',s,flags=re.S)
open('out/decor.svg','w').write(s)
o=json.load(open('scratch/labels0.json'))
def ex(id,arrow_from,ang,ln,x,y,al='left',wrap=None):
    l=next(l for l in o['labels'] if l['id'].endswith(id)); ax,ay=l['anchor']['map']
    dx,dy=arrow_from; l['anchor']['map']=[dx,dy]
    l['arrow']={'angle':float(ang),'gap':0,'length':ln}
    l['label'].update(offset=[x-dx,y-dy],align=al,valign='middle')
    if wrap:l['label']['wrap']=wrap
ex('z1ge',(778,624),0,48,846,612)
ex('z1gi',(904,688),0,52,972,676,wrap=600)
ex('z1ga',(917,838),25,42,972,856)
ex('z1gk',(1105,1049),270,32,1086,988)
ex('z1g8',(1198,1200),0,44,1258,1190)
for l in json.load(open('water-names.json'))['labels']:
    l['note']='gamemap: name; position and lines given in water-names.json'
    if 'sickle' in l['id']: l['anchor']['map']=[1302,776]; l['note']+='; moved 10 px west and 4 px north, clear of the coast and the grid line'
    o['labels'].append(l)
o['labels'].append({'id':'region.tandjana-islet','type':'region','anchor':{'map':[736,497]},'label':{'text':'Tandjana Islet','offset':[0,0],'align':'center','valign':'middle'},'note':'gamemap: printed at (738, 498)'})
json.dump(o,open('out/labels.json','w'),indent=1)
