import re
t=open('drawing.svg').read()   # the placed original's drawing
def pts(s): return [tuple(map(int,q)) for q in re.findall(r'(-?\d+),(-?\d+)',s)]
def fmt(p): return 'M'+' L'.join('%d,%d'%q for q in p)
def el(i): return re.search(r'<path id="%s"[^>]*/>\n'%re.escape(i),t).group(0)
def seq(L,a,b,new):
    """replace the run from point a to point b (both kept) by a,new,b"""
    i=L.index(a); j=L.index(b,i); return L[:i+1]+new+L[j:]
# --- shared geometry
J12=[(1227,1452),(1216,1456),(1209,1459),(1204,1467),(1205,1472),(1208,1476),(1211,1482),(1223,1484),(1234,1483),(1243,1484)]
SP=[(1288,1281),(1281,1300),(1277,1300),(1273,1281),(1267,1263)]
def geo(L):
    L=seq(L,(1236,1449),(1255,1483),J12)
    L=seq(L,(1292,1268),(1258,1251),SP)
    return L
# --- floor-1
f=el('floor-1'); d=re.search(r' d="([^"]*)"',f).group(1)
k=d.index('Z')+1; main,rest=d[:k],d[k:]
L=geo(pts(main)); L=seq(L,(1483,1146),(1477,1140),[])
t=t.replace(f,f.replace(d,fmt(L)+' Z'+rest))
# --- wall-tf8aef in pieces
w=el('wall-tf8aef'); L=geo(pts(w))
W=lambda i,p,x='':'<path id="%s" data-layer="walls" class="rm-s-wall"%s d="%s"/>\n'%(i,x,fmt(p))
U=' data-unreached="1"'
a=L.index((1208,1476)); b=L.index((1211,1482)); c=L.index((1483,1146)); e=L.index((1477,1140)); g=L.index((1214,1130)); h=L.index((1233,1103))
t=t.replace(w, W('wall-tf8aef',L[:a+1])+W('wall-31',L[b:c+1])+W('wall-32',L[e:g+1]+[(1216,1130)])
  +W('wall-33',[(1216,1130)]+L[g+1:h+1],U)+W('wall-34',L[h:]))
# --- wall-tefd77 in pieces
w=el('wall-tefd77'); L=pts(w)
i=L.index((1343,970)); j=L.index((1343,886)); m=L.index((1541,778)); n=L.index((1547,771))
t=t.replace(w, W('wall-tefd77',L[:i+1]+[(1351,970)])+W('wall-35',[(1351,970)]+L[i+1:j+1],U)+W('wall-36',L[j:m+1])+W('wall-37',L[n:]))
w=el('wall-tfe06f'); t=t.replace(w,w.replace(' d="',U+' d="'))
# --- gone
for i in ('ledge-6','wall-22','wall-23','floor-10','floor-12','wall-2','wall-24','wall-25','floor-6','floor-9','wall-29','wall-30'): t=t.replace(el(i),'')
def add(area,s):
    global t
    i=t.index('<g id="%s"'%area); j=t.index('</g>',i); t=t[:j]+s+t[j:]
F=lambda i,p,layer,cls:'<path id="%s" data-layer="%s" class="%s" d="%s Z"/>\n'%(i,layer,cls,fmt(p))
T=lambda i,p:'<path id="%s" data-layer="walls" class="rm-s-trail" d="%s"/>\n'%(i,fmt(p))
B=lambda i,p,z='':'<path id="%s" data-layer="walls" class="rm-s-wall_built" d="%s%s"/>\n'%(i,fmt(p),z)
P='rm-f-paper'; G='rm-f-floor_field'
# the orc tower
add('outpost','<circle id="wall-2" data-layer="walls" class="rm-s-wall_built" cx="1104" cy="1041" r="8"/>\n')
# caves that end now: one closed outline
E6=[(639,758),(633,757),(627,747),(627,738),(621,736),(620,742),(621,750),(625,757),(631,765)]
J8=[(1320,996),(1329,1005),(1340,1022),(1339,1027),(1331,1028),(1328,1024),(1325,1012),(1319,1001)]
add('caves',F('floor-6',E6,'floor-L0',P)+T('wall-24',E6)+F('floor-9',J8,'floor-L0',P)+T('wall-29',J8))
# the three new caves: side a, side b (from the mouth out)
C=[('floor-13','wall-38','wall-39','floor-14',[(1208,1476),(1199,1485),(1196,1494)],[(1211,1482),(1205,1488),(1202,1496)],(-14,30)),
   ('floor-15','wall-40','wall-41','floor-16',[(1477,1140),(1485,1135),(1493,1132)],[(1483,1146),(1488,1142),(1496,1138)],(29,-14)),
   ('floor-17','wall-42','wall-43','floor-18',[(1547,771),(1550,777),(1560,782)],[(1541,778),(1549,785),(1558,789)],(30,12))]
for fl,wa,wb,cx,a,b,(dx,dy) in C:
    add('caves',F(fl,a+b[::-1],'floor-L0',P)+T(wa,a)+T(wb,b))
    x,y=a[-1],b[-1]
    add('exits',F(cx,[x,(x[0]+dx,x[1]+dy),(y[0]+dx,y[1]+dy),y],'context',G))
# gates and palisades
i=t.index('<g id="lakes"'); t=t[:i]+'<g id="fortifications" data-name="Gates and palisades">\n</g>\n'+t[i:]
S=[[(1397,703),(1404,703),(1404,712),(1393,712)],[(1418,703),(1412,703),(1412,712),(1422,712)],
 [(834,694),(834,700),(842,700),(842,691)],[(834,716),(834,708),(842,708),(842,714)],
 [(1494,565),(1494,572),(1503,572),(1503,565)],[(1494,589),(1494,580),(1503,580),(1503,586)],
 [(1068,881),(1072,889),(1079,886),(1075,874)],[(1080,910),(1076,900),(1083,896),(1088,906)],
 [(1421,1168),(1435,1168),(1435,1176),(1427,1176)],[(1459,1168),(1445,1168),(1445,1176),(1454,1176)],
 [(887,1424),(892,1424),(892,1433),(885,1433)],[(917,1424),(901,1424),(901,1433),(911,1433)],
 [(1227,1452),(1227,1467),(1235,1467),(1235,1450)],[(1227,1484),(1227,1476),(1235,1476),(1235,1483)],
 # palisades
 [(1343,886),(1345,907),(1348,929),(1348,953),(1351,960),(1351,970)],
 [(1233,1103),(1216,1118),(1216,1130)],
 [(576,1366),(576,1387)],
 [(1264,959),(1264,1010)],
 [(1139,728),(1147,734),(1151,742),(1151,760)],
 [(1092,1169),(1092,1196)],[(1119,1204),(1119,1227)],[(1142,959),(1164,959)]]
for q,p in enumerate(S): add('fortifications',B('wall-%d'%(44+q),p))
open('out/drawing.svg','w').write(t)
