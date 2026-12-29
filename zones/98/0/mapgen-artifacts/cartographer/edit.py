import re,sys
f='out/drawing.svg';s=open(f).read()
def d(i): return re.search(r'id="%s"[^>]*? d="([^"]*)"'%i,s).group(1)
def pts(t): return [tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',t)]
def L(ps): return 'M'+' L'.join('%d,%d'%p for p in ps)
def setd(i,v):
    global s
    s,n=re.subn(r'(id="%s"[^>]*? d=")[^"]*'%i,lambda m:m.group(1)+v,s); assert n==1,i
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
def add(g,x):
    global s
    if '<g id="%s"'%g not in s:
        s=s.replace('</svg>','<g id="%s" data-name="%s">\n</g>\n</svg>'%(g,g.replace('-',' ').capitalize()))
    i=s.index('</g>',s.index('<g id="%s"'%g)); s=s[:i]+x+'\n'+s[i:]
nid=[max(map(int,re.findall(r'id="(?:wall|floor)-(\d+)"',s)))]
def w(g,ps,cls='rm-s-wall_built',close=False):
    nid[0]+=1; add(g,'<path id="wall-%d" data-layer="walls" class="%s" d="%s"/>'%(nid[0],cls,L(ps)+(' Z' if close else '')))
w10=pts(d('wall-10')); ix=w10.index
pal=[(1416,709),(1409,709),(1400,718),(1390,718),(1371,736),(1289,736),(1271,718),(1231,718)]
west=[(672,729),(674,739),(671,750),(673,762),(671,776)]
setd('wall-10',L([(1574,1286)]+w10[:ix((1416,709))+1]))
w('field',[(1390,661)]+w10[ix((1387,663)):ix((1237,662))+1],'rm-s-wall')
w('field',w10[ix((1231,718)):ix((677,729))+1]+[(672,729)],'rm-s-wall')
w('field',west,'rm-s-wall')
w('north-wall',pal)
w9=pts(d('wall-9')); setd('wall-9',L(w9[w9.index((671,776)):]))
subs=[x for x in d('floor-1').split('M') if x.strip()]
o=pts(subs[0]); i=o.index
out=o[i((671,776)):i((1567,1289))+1]+[(1574,1286),(1576,1280)]+o[i((1576,1276)):i((1416,709))]+pal[:-1]+o[i((1231,718)):i((677,729))+1]+west[:-1]
setd('floor-1',L(out)+' Z '+' '.join('M'+x.strip() for x in subs[1:]))
setd('wall-7',d('wall-7')+' L527,708')
s=re.sub(r'<g id="(to-port-jeuno|side-cave)".*?</g>\n','',s,flags=re.S)
for k in (46,50,51,52): rm('wall-%d'%k)
for k,p in {47:[(867,793),(867,814)],48:[(999,803),(999,824)],49:[(1018,869),(1018,890)],53:[(1398,804),(1414,791)],54:[(1259,825),(1280,825)],55:[(1227,799),(1248,799)]}.items(): setd('wall-%d'%k,L(p))
for p in ([(826,756),(826,779)],[(1157,782),(1157,804)],[(1361,855),(1383,855)]): w('old-walls',p)
# west rampart, with its wall walk
E=[(809,623),(790,642),(790,667),(795,674),(795,685),(799,690),(799,710),(764,710),(763,711),(763,716),(772,726),(772,752),(772,762),(772,775),(777,782),(777,797),(796,815),(796,841)]
W=[(804,617),(783,639),(783,669),(788,676),(788,687),(792,692),(792,703),(762,703),(756,709),(756,718),(765,728),(757,731),(757,742),(765,742),(765,752),(765,762),(765,777),(769,782),(761,783),(761,796),(769,796),(770,799),(789,817),(789,839)]
g='west-rampart'
add(g,'<path id="floor-%d" data-layer="floor-L1" class="rm-f-floor_built" d="%s Z"/>'%(nid[0]+1,L(E+W[::-1]))); nid[0]+=1
w(g,E[:12]);w(g,E[12:]);w(g,W[:11]);w(g,W[11:15]);w(g,W[15:18]);w(g,W[18:])
g='middle-wall'
w(g,[(1057,792),(1057,848),(1071,862),(1083,862),(1088,867),(1088,875)]);w(g,[(1088,885),(1088,921),(1092,926),(1092,935)])
g='south-west-wall'
w(g,[(978,1139),(992,1126),(991,1088),(1013,1066)]);w(g,[(1021,1059),(1028,1050)])
g='south-gate'
w(g,[(1424,1370),(1434,1370)]);w(g,[(1444,1370),(1447,1370)])
w('campaign-fort',[(997,837),(1019,837),(1019,859),(997,859)],close=True)
open(f,'w').write(s)
