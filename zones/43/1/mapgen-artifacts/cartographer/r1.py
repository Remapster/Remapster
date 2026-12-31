import re,json
p='out/drawing.svg'; t=open(p).read()
def pts(s): return re.findall(r'\d+,\d+',s)
def get(i): return re.search(r'(<path id="%s"[^>]*? d=")([^"]*)(")'%re.escape(i),t)
def swap(i,a,b):
    """replace run a (either direction) by b in path i"""
    global t
    m=get(i); d=m[2]
    for x,y in ((a,b),(a[::-1],b[::-1])):
        s=' L'.join(x)
        if d.count(s)==1:
            d=d.replace(s,' L'.join(y)); t=t[:m.start(2)]+d+t[m.end(2):]; return
    raise SystemExit((i,a,'not found'))
bul=[
 ('wall-t004e8.1','726,900 732,908 737,925 734,929 734,937 726,947','729,900 742,914 749,926 755,934 753,943 745,949 733,951 727,956'),
 ('wall-t90857.1','791,1157 795,1162 801,1182 798,1186 798,1193 790,1203','793,1156 802,1165 810,1175 814,1185 819,1192 815,1200 800,1205 792,1210'),
 ('wall-t07dd9.1','937,1276 931,1267 926,1255 929,1247 929,1240 939,1226','937,1276 925,1265 916,1254 911,1244 909,1237 914,1229 925,1226 935,1222'),
 ('wall-tfcd61.1','1129,1339 1125,1334 1119,1315 1122,1311 1122,1304 1132,1289','1126,1339 1114,1325 1106,1312 1101,1302 1107,1293 1117,1290 1127,1286'),
]
for i,a,b in bul:
    m=get(i); P=pts(m[2]); k=P.index(a.split()[0]); print(i,P[max(0,k-3):k+9])
    swap(i,a.split(),b.split()); swap('floor-1',a.split(),b.split())
# hump
ring='841,1199 847,1196 857,1197 861,1205 861,1213 855,1217 846,1217 841,1208'.split()
m=get('floor-1'); print('attrs',m[1][:200],'subpaths',m[2].count('M'))
def area(P):
    q=[tuple(map(int,s.split(','))) for s in P]
    return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))/2
subs=re.findall(r'M[^M]*',m[2]); print([round(area(pts(s))) for s in subs])
h=ring if area(ring)*area(pts(subs[0]))<0 else ring[::-1]
d=m[2].rstrip()+' M'+' L'.join(h)+' Z'
t=t[:m.start(2)]+d+t[m.end(2):]
t,n=re.subn(r'<path id="ledge-90"[^>]*/>','<path id="wall-20" class="rm-s-wall" data-layer="walls" d="M'+' L'.join(ring)+' Z"/>\n<path id="ledge-92" class="rm-s-wall" data-layer="walls" d="M853,965 L865,966 L876,968 L883,970"/>\n<path id="ledge-93" class="rm-s-wall" data-layer="walls" d="M841,977 L848,976 L860,975 L873,975"/>',t); assert n==1
t,n=re.subn(r'<path id="ledge-t4f154\.2"[^>]*/>\n','',t); assert n==1
for i in('wall-20','ledge-92','ledge-93'): assert t.count('"%s"'%i)==1
open(p,'w').write(t)
