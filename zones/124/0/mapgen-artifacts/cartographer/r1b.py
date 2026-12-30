import re
s=open('out/drawing.svg').read()
n=max(int(x) for x in re.findall(r'id="(?:wall|floor|ledge)-(\d+)"',s))
def rep(i,a,b,tail=None,pit=None):
    global s,n
    t=re.search(rf'<path id="{i}"[^>]*/>',s)[0]; assert t.count(a)==1,(i,a)
    if tail is None: s=s.replace(t,t.replace(a,b)); return
    p,q=t.split(a); n+=1
    second=f'<path id="wall-{n}" class="rm-s-trail" data-layer="walls" d="M{tail}{q}'
    n+=1
    s=s.replace(t,p+b+'"/>\n'+second+f'\n<path id="wall-{n}" class="rm-s-wall" data-layer="walls" data-pit="1" d="{pit}"/>'); print(i,n-1,n)
SE='M1386,1385 L1387,1382 L1391,1381 L1395,1383 L1397,1388 L1392,1393 L1391,1388 Z'
E='M1138,1074 L1134,1075 L1132,1079 L1134,1084 L1140,1085 L1144,1082 L1143,1080 L1139,1079 Z'
rep('floor-3','L1391,1392 L1395,1388 L1394,1385 L1390,1383 L1386,1384','L1392,1393 L1391,1388 L1386,1385')
rep('wall-58','L1386,1384 L1390,1383 L1394,1385 L1395,1388 L1391,1392','L1386,1385','1392,1393',SE)
rep('floor-2','L1138,1073 L1133,1078 L1136,1082 L1142,1081','L1138,1074 L1139,1079 L1143,1080')
rep('wall-57','L1142,1081 L1136,1082 L1133,1078 L1138,1073','L1143,1080','1138,1074',E)
open('out/drawing.svg','w').write(s)
