import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.replace('L','').replace('M','').split() if p!='Z']
D=lambda pts,close=False:'M'+' L'.join('%d,%d'%p for p in pts)+(' Z' if close else '')
t=open('scratch/original.svg').read()
def get(i): return re.search(r'(<path id="%s"[^>]*? d=")([^"]*)(")'%i,t)
def put(i,d):
    global t
    m=get(i); t=t[:m.start(2)]+d+t[m.end(2):]
north=P("788,583 793,574 790,558 793,548 796,538 804,529 812,522 820,518 825,507 832,504 838,507 839,518 845,523 853,530 864,531 868,537 872,543")
east=P("1228,991 1230,1004 1238,1012 1240,1016 1251,1017 1260,1023 1258,1034 1254,1040 1257,1050 1259,1058 1258,1066 1254,1070 1257,1080 1255,1091 1249,1100 1243,1102 1235,1100 1228,1110 1224,1111 1224,1121 1219,1127 1206,1126 1198,1130")
south=P("978,1583 985,1586 993,1588 1000,1598 997,1606 991,1608 986,1606 980,1601 977,1592 970,1589 967,1584")
def cyc(r,a,b,new):
    i=r.index(a); r=r[i:]+r[:i]; j=r.index(b); print('replaced',a,b,j-1,'points'); return [a]+new+r[j:]
rings=[P(s) for s in re.split(r'(?=M)',get('floor-1')[2]) if s.strip()]
r=rings[0]
r=cyc(r,(780,586),(867,553),north)
r=cyc(r,(1222,984),(1186,1131),east)
r=cyc(r,(978,1578),(965,1577),south)
assert (669,680) in r and (1384,605) in r
gone={(1117,714),(1101,653),(1235,653),(1101,787),(1235,787)}
rest=[x for x in rings[1:] if x[0] not in gone]; print(len(rings),len(rest)+1)
put('floor-1',' '.join(D(x,True) for x in [r]+rest))
w=lambda i:P(get(i)[2])
a=w('wall-t3958b'); a=[(867,553)]+north[::-1]+a[a.index((780,586)):]+[(669,680)]; put('wall-t3958b',D(a))
a=w('wall-tf1710'); put('wall-tf1710',D(a[:a.index((867,553))+1]))
k=east.index((1257,1050))
a=w('wall-t496fc'); put('wall-t496fc',D(east[:k+1][::-1]+a[a.index((1222,984)):]))
a=w('wall-tdd6da'); put('wall-tdd6da',D(a[:a.index((1186,1131))+1]+east[k:][::-1]))
put('wall-t9bcac',D([(1384,605)]+w('wall-t9bcac')))
k=south.index((991,1608))
a=w('wall-t74210'); put('wall-t74210',D(a[:a.index((965,1577))+1]+south[k:][::-1]))
a=w('wall-t64e9f'); put('wall-t64e9f',D(south[:k+1][::-1]+a[a.index((978,1578)):]))
for g in 'crag-of-mea tunnel-west tunnel-maze exit-meriphataud exit-sarutabaruta exit-buburimu exit-maze-of-shakrami'.split():
    t,n=re.subn(r'<g id="%s".*?</g>\n?'%g,'',t,flags=re.S); assert n==1
m=get('ledge-tbe5a5'); e=t.index('\n',m.end())+1
t=t[:e]+''.join('<path id="%s" data-layer="slopes" class="rm-s-slope" d="%s"/>\n'%(i,D(P(p))) for i,p in (
 ('ledge-18',"1172,666 1174,660 1178,655 1183,651 1189,650 1196,652 1202,657 1205,663"),
 ('ledge-19',"1101,732 1103,726 1108,721 1114,718 1120,717 1126,719 1131,724 1133,730")))+t[e:]
open('out/drawing.svg','w').write(t)
