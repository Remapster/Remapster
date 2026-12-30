import re
f='out/drawing.svg'; s=open(f).read()
def sub(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# F007
sub('L1675 984 L1681 982 L1676 967','L1675 984 L1679 985 L1682 979 L1681 973 L1677 969 L1676 967',1)
# D-10, E-12, F-9: the cliff stands farther out
sub('L565 1362 L560 1359 L553 1346 L536 1344 L523 1333 L519 1321 L524 1289 L559 1258','L565 1362 L558 1357 L555 1348 L557 1341 L554 1334 L550 1330 L543 1328 L528 1333 L523 1325 L523 1318 L527 1309 L527 1299 L530 1294 L539 1292 L546 1293 L554 1289 L558 1284 L557 1275 L560 1265 L559 1258',2)
sub('L571 1514 L577 1514 L583 1507 L590 1479 L599 1475 L603 1468 L623 1451','L570 1515 L576 1518 L583 1514 L590 1509 L590 1494 L594 1487 L604 1484 L609 1486 L617 1483 L622 1477 L622 1467 L625 1460 L623 1451',2)
sub('L752 1158 L755 1164 L766 1171 L778 1175 L781 1186 L790 1199 L810 1195','L752 1158 L751 1166 L755 1175 L755 1186 L759 1193 L764 1197 L772 1196 L780 1199 L790 1200 L810 1195',2)
# Kuftal Tunnel: the loop to the south
E=[(1081,559),(1085,567),(1085,572),(1081,577),(1082,581),(1086,583),(1093,582),(1097,578),(1100,571),(1101,556),(1099,541)]
W=[(1107,539),(1111,556),(1108,574),(1104,583),(1098,589),(1090,590),(1079,588),(1073,583),(1073,575),(1077,568),(1073,564),(1077,561)]
d='M'+' L'.join(f'{x} {y}' for x,y in E+W)+' Z'
s,n=re.subn(r'(<path id="floor-123"[^>]*? d=")[^"]*',lambda m:m[1]+d,s); assert n==1
# ledges
k=max(map(int,re.findall(r'id="ledge-(\d+)"',s)),default=0)
def ledge(area,pts):
    global s,k
    k+=1; i=s.index('</g>',s.index(f'<g id="{area}"'))
    s=s[:i]+f'<path id="ledge-{k}" data-layer="walls" class="rm-s-wall_built" d="M'+' L'.join(f'{x} {y}' for x,y in pts)+'"/>\n'+s[i:]
for a,dx,dy in [('ruin-west',0,0),('ruin-central',512,160),('ruin-south',192,384),('ruin-scorchvale',-256,544)]:
    ledge(a,[(x+dx,y+dy) for x,y in [(678,776),(676,780),(677,787),(680,790),(684,790)]])
for a,p in [('ruin-west',[(714,821),(720,821)]),('ruin-west',[(790,778),(790,790)]),('ruin-south',[(981,1195),(981,1200)]),('ruin-south',[(874,1130),(886,1130)]),('ruin-central',[(1269,907),(1269,913)]),('ruin-scorchvale',[(459,1259),(459,1265)]),('ruin-scorchvale',[(491,1354),(491,1366)]),('high-plateau',[(522,1493),(533,1493)])]: ledge(a,p)
open(f,'w').write(s)
