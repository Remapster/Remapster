import re
p='out/drawing.svg';s=open(p).read()
def ins(a,n,b):
    global s
    c=0
    for x,y in((a,b),(b,a)):
        o=f'L{x} L{y}';k=s.count(o);s=s.replace(o,f'L{x} L{n} L{y}');c+=k
        o=f'M{x} L{y}';k=s.count(o);s=s.replace(o,f'M{x} L{n} L{y}');c+=k
    print(n,c)
ins('569,1276','565,1289','564,1294')
ins('1368,790','1350,792','1342,793')
ins('1446,969','1431,971','1418,972')
ins('1464,1083','1478,1078','1485,1075')
ins('1389,1292','1387,1289','1383,1282')
ins('1322,1356','1344,1354','1349,1353')
o='d="M580,1297 L587,1299'
assert s.count(o)==1
s=s.replace(o,'d="M565,1289 L570,1292 L574,1296 L580,1297 L587,1299')
ch={1:'M1350,792 L1357,810 L1358,835 L1377,881',2:'M1418,945 L1431,971',3:'M1478,1078 L1472,1090 L1471,1107',4:'M1387,1289 L1365,1317 L1344,1354'}
g='<g id="east-fields" data-name="The fields in the east">\n';i=s.index('</g>',s.index(g))
s=s[:i]+''.join(f'<path id="chain-wall-{k}" data-layer="walls" class="rm-s-wall" d="{d}"/>\n' for k,d in ch.items())+s[i:]
open(p,'w').write(s)
