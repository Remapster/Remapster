import re,subprocess,json
from shapely.geometry import Polygon,LineString,MultiPolygon
from shapely.ops import unary_union
s=open('drawing.svg').read()
def pts(d): return [(float(a),float(b)) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
def D(i): return re.search(r'id="%s"[^>]* d="([^"]+)"'%re.escape(i),s).group(1)
def W(i): return pts(D(i))
def subs(i): return [pts(x) for x in D(i).split('M')[1:]]
f1=subs('floor-1')
floor=[Polygon(f1[0])]+[Polygon(W('floor-%d'%k)) for k in range(2,11)]
# coasts beyond the drawing, loosely after the zone's own cliffs
NW=[(918,608),(908,590),(888,572),(850,560),(800,552),(742,560),(690,580),(640,612),(585,634),(520,646),(450,640),(390,652),(320,676),(250,690),(180,684),(110,694),(50,690),(0,696)]
NE=[(1216,842),(1222,826),(1228,802),(1243,774),(1252,742),(1272,712),(1306,684),(1338,650),(1384,622),(1430,580),(1488,548),(1550,532),(1620,538),(1690,512),(1760,506),(1830,476),(1900,470),(1970,446),(2048,438)]
SW=[(704,1078),(684,1088),(652,1086),(618,1068),(572,1054),(528,1026),(486,1008),(440,992),(384,988),(342,986),(326,996),(328,1040),(344,1052),(379,1043),(392,1053),(430,1053),(446,1038),(464,1052),(451,1074),(451,1106),(467,1118),(453,1131),(451,1163),(465,1182),(449,1195),(430,1186),(405,1208),(390,1233),(400,1247),(387,1265),(395,1304),(414,1309),(442,1301),(450,1340),(426,1386),(422,1428),(442,1480),(432,1560),(440,1640),(420,1730),(430,1820),(412,1910),(420,1980),(414,2048)]
S=[(960,1482),(954,1502),(942,1524),(938,1556),(924,1592),(928,1636),(912,1680),(916,1730),(900,1782),(906,1840),(890,1900),(894,1960),(880,2010),(882,2048)]
N=NW[::-1]+W('wall-t7585c')[1:6]+W('wall-9')+[(940,650),(975,650),(1000,700),(1056,700),(1066,760),(1130,770),(1190,775),(1165,815)]+W('wall-10')+W('floor-7')[4:6]+NE+[(2048,0),(0,0)]
L=SW[::-1]+[(712,1074),(720,1065),(725,1066),(740,1074)]+W('wall-8')+[(745,1140),(740,1200),(780,1212)]+W('wall-7')+[(810,1236),(800,1270),(850,1280),(930,1290),(960,1350),(1000,1400),(985,1440),(1005,1460),(1008,1477)]+W('wall-11')+W('floor-8')[5:3:-1][:0]+[(983,1493),(972,1499),(967,1499),(966,1485)]+S
N,L=Polygon(N),Polygon(L)
print(N.is_valid,L.is_valid)
lobe=[Polygon(W('wall-1')+[(975,772),(978,762),(979,752)]),Polygon(W('wall-3')+W('wall-4')[::-1])]
# free stacks and stones in the sea
rock={'stack-north':[(885,673),(893,669),(903,672),(908,681),(905,691),(897,699),(886,697),(879,689),(880,680)],
'stack-west':[(940,889),(949,888),(956,893),(957,901),(951,908),(941,908),(934,903),(935,894)]}
rp=[Polygon(p) for p in rock.values()]
sea=Polygon([(0,0),(2048,0),(2048,2048),(0,2048)]).difference(unary_union([N.buffer(0),L.buffer(0)]+floor+lobe+rp))
P=[p for p in sea.geoms if p.area>12]
print([(round(p.area),p.bounds) for p in P])
def d(c,z=True): return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in c)+(' Z' if z else '')
out={k:[] for k in('reef-path','inner-caves','closed-shores','sea-rocks')}
dd=' '.join(d(r.coords[:-1]) for p in P for r in [p.exterior,*p.interiors] if Polygon(r).area>3)
out['sea-rocks'].append(f'<path id="water.sea" class="rm-f-water" data-layer="water" fill-rule="evenodd" d="{dd}"/>')
for n,c in(('north-west',NW),('north-east',NE),('south-west',SW),('south',S)):
  out['closed-shores'].append(f'<path id="coast.{n}" class="rm-s-decoration" data-layer="decorations" d="{d(c,False)}"/>')
for n,c in rock.items():
  out['sea-rocks'].append(f'<path id="{n}" class="rm-f-paper rm-s-decoration" data-layer="landmarks" d="{d(c)}"/>')
def wreck(i,ls):
  q=[]
  for x1,y1,x2,y2,w in ls:
    l=((x2-x1)**2+(y2-y1)**2)**.5; nx,ny=-(y2-y1)/l*w/2,(x2-x1)/l*w/2
    q.append(d([(x1+nx,y1+ny),(x2+nx,y2+ny),(x2-nx,y2-ny),(x1-nx,y1-ny)]))
  for n,z in enumerate(q,1): out['sea-rocks'].append(f'<path id="wreck.{i}-{n}" class="rm-f-paper rm-s-detail" data-layer="decorations" d="{z}"/>')
wreck('east',[(1228,898,1238,950,5),(1246,908,1254,934,8)])
wreck('west',[(884,1160,924,1192,5),(912,1164,932,1174,8)])
wreck('south',[(1146,1322,1130,1376,5),(1158,1342,1150,1364,8)])
wreck('north-west',[(840,806,880,850,5),(868,804,875,826,5)])
out['reef-path'].append('<path id="planks.north" class="rm-s-detail" data-layer="decorations" d="M1016,765 L1016,774 M1021,766 L1021,774 M1026,766 L1026,771 M1031,766 L1031,771"/>')
t=subprocess.check_output(['git','show','HEAD:./decor.svg'],text=True)
t=re.sub(r'(<g id="[^"]*"[^>]*>\n).*?(</g>)',r'\1\2',t,flags=re.S)
for k,v in out.items():
  t=re.sub(r'(<g id="%s"[^>]*>\n)'%k,lambda m:m.group(1)+''.join(x+'\n' for x in v),t)
open('out/decor.svg','w').write(t)
