import re,subprocess,math
subprocess.run('cp drawing.svg out/drawing.svg; chmod u+w out/drawing.svg',shell=True)
P='out/drawing.svg'; s=open(P).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
def line(i): return re.search(r'<path id="%s" [^>]*/>\n'%re.escape(i),s).group(0)
def rm(i): sub(line(i),'')
def setd(i,d):
    l=line(i); sub(l,re.sub(r' d="[^"]*"',' d="%s"'%d,l))
def getd(i): return re.search(r' d="([^"]*)"',line(i)).group(1)
def rmgroup(g):
    global s
    s,n=re.subn(r'<g id="%s".*?</g>\n'%g,'',s,flags=re.S); assert n==1,g
def pd(*pts): return 'M'+' L'.join('%d,%d'%p for p in pts)
new={}
cnt=[100]
def wall(d,area,cls='rm-s-wall_built',id=None):
    if not id: id='wall-%d'%cnt[0]; cnt[0]+=1
    new.setdefault(area,[]).append('<path id="%s" data-layer="walls" class="%s" d="%s"/>'%(id,cls,d)); return id
# --- main floor
f=getd('floor-1')
def fsub(a,b):
    global f
    assert f.count(a)==1,(f.count(a),a); f=f.replace(a,b)
i=f.index('L1357,885 L1363,879'); j=f.index('L1226,692')
EAST=[(1355,888),(1336,888),(1336,870),(1319,852),(1319,840),(1272,792),(1259,792),(1233,766),(1233,694)]
f=f[:i]+' '.join('L%d,%d'%p for p in EAST)+' '+f[j:]
fsub('L1482,1099 L1482,1078','L1488,1102 L1493,1102 L1495,1103 L1497,1108 L1500,1126 L1504,1128 L1503,1115 L1505,1102 L1503,1090 L1504,1079 L1500,1079 L1495,1076 L1491,1075 L1486,1077')
fsub('L525,790 L506,793 L504,796 L504,801 L502,807','L525,790 L515,791 L505,801 L502,807')
setd('floor-1',f)
# D-6 closed gatehouse
w=getd('wall-1'); a,b=w.split('L506,793 L504,796 L504,801 ')
setd('wall-1',a+'L515,791'); 
l=line('wall-1'); sub(l,l+'<path id="wall-77" data-layer="walls" class="rm-s-wall" d="M505,801 %s"/>\n'%b)
wall(pd((515,791),(505,801)),'forts')
# east shore: rock, then the fort wall; the old edge becomes coast only
w=getd('wall-2'); i=w.index('L1357,885'); j=w.index('L1243,696'); old=w[i:j]
rest=w[w.index('L1226,692'):]
setd('wall-2','M1233,694 '+rest)
l=line('wall-2'); sub(l,l+'<path id="wall-78" data-layer="walls" class="rm-s-wall" d="M1352,897 L1352,895 L1355,888"/>\n')
wall(pd(*EAST),'forts')
coast=old[old.index('L1417,872'):].strip()
c67=getd('wall-67'); pts=coast.split(' ')
setd('wall-67',c67+' '+' '.join(reversed(pts)))
setd('wall-68',getd('wall-68')+' L1553,1049 L1552,1057 L1554,1069 L1550,1095 L1543,1102')
# Jeuno road closed
setd('wall-4',getd('wall-4').replace('M1481,1078','M1504,1079 L1500,1079 L1495,1076 L1491,1075 L1486,1077'))
setd('wall-5',getd('wall-5')+' L1488,1102 L1493,1102 L1495,1103 L1497,1108 L1500,1126 L1504,1128')
wall('M1504,1079 L1503,1090 L1505,1102 L1503,1115 L1504,1128','downs','rm-s-wall')
rmgroup('jeuno-road'); rmgroup('artisan-bridge')
# --- ramps through the ledges
setd('ledge-t47c7f','M814,609 L816,617 L817,625 L817,636')
wall('M817,636 L827,636 L827,651','ramps')
wall('M819,643 L819,650 L817,655','ramps')
setd('ledge-t15332',getd('ledge-t15332').replace('M784,718 L786,713 L784,701','M785,699'))
wall('M785,699 L795,699 L795,713','ramps')
wall('M787,707 L787,718','ramps')
setd('ledge-t35a21','M774,749 L777,748 L783,741 L784,730')
wall('M774,749 L774,763 L757,763','ramps')
wall('M754,755 L766,755','ramps')
o=getd('ledge-t40f9c'); k=o.index('L707,783')
setd('ledge-t40f9c',o[:k]+'L709,783')
l=line('ledge-t40f9c'); sub(l,l+'<path id="ledge-20" data-layer="walls" class="rm-s-wall" d="M701,785 L698,784 L694,785 L684,783 L675,784"/>\n')
wall('M709,783 L709,787','ramps')
wall('M701,785 L701,795 L718,795','ramps')
# --- forts
for i in range(25,60): rm('wall-%d'%i) 
for i in range(60,67): rm('wall-%d'%i)
rmgroup('ruins')
F=lambda *p: wall(pd(*p),'forts')
F((664,607),(713,607),(718,602)); F((724,596),(729,591),(729,566))
F((798,598),(798,618)); F((798,628),(798,672),(785,672),(768,689),(768,702),(732,738),(720,738),(702,756),(702,762),(689,762)); F((679,762),(662,762))
F((1118,663),(1118,761),(1086,761),(1086,775)); F((1086,785),(1086,818))
F((1086,799),(1189,799),(1189,829),(1213,829),(1213,875)); F((1213,885),(1213,931)); F((1213,918),(1179,918),(1159,938))
wall('M1257,930 L1280,930 L1280,952 L1257,952 Z','forts')
F((1088,1064),(1088,1091)); F((1088,1101),(1088,1128))
F((759,1086),(764,1086)); F((772,1086),(777,1086))
W=lambda *p: wall(pd(*p),'field-walls')
W((817,714),(817,742));W((798,764),(818,764));W((894,690),(894,711));W((895,747),(895,775));W((1022,766),(1022,794));W((1025,805),(1048,805))
W((960,826),(960,847));W((960,865),(960,892));W((877,897),(877,918));W((772,898),(800,898));W((742,1023),(742,1051))
# K-8 fort: wall walks, two lines
F((1329,1074),(1347,1057)) ; F((1347,1057),(1352,1062),(1346,1068),(1350,1072),(1342,1080)); F((1333,1081),(1338,1076))
F((1353,1051),(1367,1036),(1382,1036),(1392,1045),(1408,1045),(1420,1033))
F((1353,1051),(1358,1056),(1370,1041),(1380,1041),(1389,1051),(1393,1051)); F((1393,1058),(1406,1058),(1406,1051),(1411,1051),(1424,1038))
F((1329,1100),(1342,1113),(1347,1108),(1333,1095))
F((1354,1125),(1348,1119),(1353,1114),(1370,1134),(1392,1134),(1392,1127),(1404,1127)); F((1404,1134),(1406,1134),(1411,1129))
F((1354,1125),(1366,1139),(1409,1139),(1414,1136))
F((1450,1065),(1437,1070),(1436,1073)); F((1432,1081),(1430,1084),(1434,1097))
F((1416,1159),(1406,1169)); F((1400,1175),(1382,1193))
# --- burrows
m=re.search(r'<g id="burrows".*?</g>\n',s,flags=re.S); b=['<g id="burrows" data-name="Burrows">']; n=[28]
ex=[((1010,937),(1015,942),(-1,1),'wall-t0be4f','wall-18','floor-11'),((878,1047),(873,1042),(1,-1),'wall-t0fcf6','wall-19','floor-14'),((745,658),(750,663),(-1,1),'wall-t6853a','wall-20','floor-20'),((1230,1289),(1225,1294),(-1,-1),'wall-t93b20','wall-21','floor-21'),((882,823),(887,818),(1,1),'wall-t01d46','wall-22','floor-23'),((1161,818),(1166,823),(-1,1),'wall-t20143','wall-23','floor-24'),((562,855),(567,850),(-1,-1),'wall-t866c1','wall-24','floor-25')]
no=[((905,910),(910,905),(1,1),'wall-t5d63f','floor-12'),((1079,1010),(1074,1015),(-1,-1),'wall-t774cd','floor-13'),((1006,1047),(1001,1042),(1,-1),'wall-tf7f9d','floor-15'),((782,855),(777,850),(1,-1),'wall-tc11f1','floor-16'),((654,1015),(649,1010),(1,-1),'wall-tf1c03','floor-17'),((1266,969),(1271,974),(-1,1),'wall-t52572','floor-18'),((1170,1143),(1175,1138),(-1,-1),'wall-t09e4f','floor-19'),((1102,745),(1097,750),(-1,-1),'wall-ted821','floor-22')]
o=lambda p,d,k:(p[0]+d[0]*k,p[1]+d[1]*k)
fl='<path id="%s" data-layer="%s" class="rm-f-paper"%s d="%s Z"/>'; tr='<path id="%s" data-layer="walls" class="rm-s-trail" d="%s"/>'
for p,q,d,a1,a2,fid in ex:
    b+=[fl%(fid,'floor-L0','',pd(p,o(p,d,10),o(q,d,10),q)),tr%(a1,pd(p,o(p,d,10))),tr%(a2,pd(q,o(q,d,10)))]
for p,q,d,a1,fid in no:
    b+=[fl%(fid,'floor-L0','',pd(p,o(p,d,10),o(q,d,10),q)),tr%(a1,pd(p,o(p,d,10),o(q,d,10),q))]
s=s.replace(m.group(0),'\n'.join(b)+'\n</g>\n')
names={'forts':'Fort Walls','field-walls':'Field Walls','ramps':'Stone Ramps'}
for g,ls in new.items():
    t='\n'.join(ls)+'\n'
    if g=='downs': sub(line('wall-5'),line('wall-5')+t)
    else: s=s.replace('<g id="coast"','<g id="%s" data-name="%s">\n%s</g>\n<g id="coast"'%(g,names[g],t))
open(P,'w').write(s)
