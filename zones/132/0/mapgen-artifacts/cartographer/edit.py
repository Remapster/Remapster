import re
P='out/drawing.svg'; s=open(P).read()
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*? d=")[^"]*'%re.escape(i),lambda m:m.group(1)+d,s); assert n==1,i
def getd(i): return re.search(r'<path id="%s"[^>]*? d="([^"]*)'%re.escape(i),s).group(1)
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%re.escape(i),'',s); assert n==1,i
for g in ('ways-out','crag-of-holla'):
    s,n=re.subn(r'<g id="%s".*?</g>\n'%g,'',s,flags=re.S); assert n==1
for i in 'wall-t33940 wall-tca321 wall-td357e wall-t81495 wall-t69569 wall-t9674c wall-t46d55 wall-t70997 wall-td1730 wall-t6724c wall-t9fae1'.split()+['floor-%d'%k for k in range(2,16)]: rm(i)
s=s.replace('<g id="tunnels" data-name="Tunnels">','<g id="tunnels" data-name="Hollow">')
# gorge ends closed at their tips
def pt(i,old,new):
    d=getd(i); assert d.count(old)==1,(i,old); setd(i,d.replace(old,new))
pt('ledge-taa7a4','M811,887','M826,886 L811,887'); pt('ledge-t4bfe4','L820,885','L826,886')
pt('ledge-t4ec6e','M971,854','M969,856'); pt('ledge-teb577','M980,856','M969,856 L980,856')
pt('ledge-tb1757','M1066,1257','M1077,1257 L1066,1257'); pt('ledge-t22057','M1075,1259','M1077,1257')
pt('ledge-td93dc','L905,1383','L905,1399'); pt('ledge-t7953d','L908,1396','L905,1399')
pt('ledge-t0495f','L1130,777','L1130,777 L1143,777'); pt('ledge-t85a1e','M1141,778','M1143,777')
pt('ledge-t51849','M1260,757','M1257,759'); pt('ledge-t48937','L1269,759','L1257,759')
pt('ledge-t8d35c','L1419,681','L1430,682'); pt('ledge-t56dbc','M1428,683','M1430,682')
pt('ledge-te6dcd','M1515,744','M1526,744'); pt('ledge-t9b0a7','M1523,746','M1526,744')
# F-7: the drop runs on where the cave mouth was
pt('ledge-t2b204','L793,918','L793,918 L795,925 L801,933 L812,934')
# new outer walls
east='1587,848 1602,851 1617,852 1631,852 1639,853 1643,861 1645,871 1648,879 1648,888 1645,896 1645,904 1640,910 1629,912 1620,917 1616,926 1614,935 1608,942 1598,943 1588,945 1577,943'
south_l='1077,1506 1077,1514 1083,1518 1091,1517 1099,1520 1110,1521 1121,1518 1130,1516 1135,1510'
north='559,443 564,435 564,417 568,407 581,405 599,403 609,405 619,402 626,393 630,383 628,371 628,360 630,347 635,341 644,341 650,347 653,360 651,376 651,394 652,406 650,420 645,426 630,427 616,428 608,426 594,432 588,443'
def L(p): return 'M'+' L'.join(p.split())
setd('wall-t4be82',L(east)); rm('wall-t7a8a4'); rm('wall-tcfd04'); rm('wall-t93061')
d=getd('wall-t19cc7'); setd('wall-t19cc7',d[:d.index(' L1584,949')])
d=getd('wall-t745ba'); setd('wall-t745ba',d[:d.index(' L1077,1536')]+' L'+' L'.join(south_l.split()[1:]))
d=getd('wall-t929df'); setd('wall-t929df','M'+d[d.index('1135,1510'):])
s=s.replace('<g id="outer-rock" data-name="Outer rock">\n','<g id="outer-rock" data-name="Outer rock">\n<path id="wall-5" data-layer="walls" class="rm-s-wall" d="%s"/>\n'%L(north))
# K-8 hillocks
s=s.replace('</svg>','<g id="hillocks" data-name="Hillocks">\n<path id="ledge-slope" data-layer="slopes" class="rm-s-slope" d="X"/>\n</g>\n</svg>') if 0 else s
# floor
subs=re.findall(r'M[^M]*',getd('floor-1'))
o=subs[0].replace('M','').replace('L','').replace('Z','').split()
def splice(a,b,new):
    global o
    i,j=o.index(a),o.index(b); print(a,b,i,j,o[min(i,j):max(i,j)+1][:60])
    new=new.split()
    if i<j: o=o[:i]+new+o[j+1:]
    else: raise SystemExit('order '+a+b)
import sys
if len(sys.argv)>1: print([ (k,o.index(k) if k in o else None) for k in '559,443 588,443 1077,1506 1135,1510 1587,848 1577,943 1606,855 1565,939 1540,726 1425,654'.split()])
splice('1077,1506','1135,1510',south_l)
splice('1577,943','1587,848',' '.join(east.split()[::-1]))
splice('1540,726','1425,654','1540,726 1522,723 1505,722 1494,724 1489,726 1472,726 1462,721 1457,717 1452,708 1450,701 1452,690 1448,664 1425,654')
i,j=(o.index(k) if k in o else None for k in ('588,443','559,443')); print(i,j,len(o))
if i<j: o=o[:i]+north.split()[::-1]+o[j+1:]
else: o=o[:j]+north.split()+o[i+1:]
pond='M976,872 L980,873 L982,874 L985,879 L985,886 L981,889 L972,890 L966,886 L968,879 L971,874 Z'
new=['M'+' L'.join(o)+' Z']+[x.strip() for x in subs[1:7]+subs[13:16]]+[pond]
setd('floor-1',' '.join(new))
s=s.replace('</svg>','''<g id="hillocks" data-name="Hillocks">
<path id="slope-1" data-layer="slopes" class="rm-s-slope" d="M1320,1112 L1325,1103 L1333,1097 L1344,1095 L1355,1098 L1363,1105 L1367,1113"/>
<path id="slope-2" data-layer="slopes" class="rm-s-slope" d="M1382,990 L1386,980 L1394,973 L1406,970 L1418,972 L1427,979 L1432,990"/>
</g>
</svg>''')
open(P,'w').write(s)
