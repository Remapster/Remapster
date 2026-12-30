import re
p='out/drawing.svg'; s=open(p).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
def d(i): return re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,s).group(1)
def rm(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
for i in ('wall-300','wall-301','wall-302'): rm(i)
sub('M1264,959 L1264,1010','M1258,944 L1262,955 L1264,959 L1264,1013')
sub('M911,825 L921,836','M907,818 L911,825 L921,836 L924,842')
sub('M1139,728 L1147,734','M1134,723 L1139,728 L1147,734')
P=lambda i:re.findall(r'[\d]+,[\d]+',d(i))
def run(i,a,b):
    q=P(i); k=q.index(a); q=q[k:]+q[:k]; return q[:q.index(b)+1]
def path(q): return 'M'+' L'.join(q)+' Z'
north=(run('wall-11','1178,1109','1166,1109')+run('wall-13','1164,1119','1164,1119'))
# banks, each closed line runs down one side and up the other
# 11 is listed: west top (1166,1104) -> south bank -> east bank up -> top -> west bank down
a=run('wall-11','1172,1112','1166,1109')
b=run('wall-13','1172,1119','1164,1119')      # listed: ... east bank upwards, over the top, west
b=P('wall-13')
# wall-13 listed: west bank down 1163,1160..1168,1202, 1172,1203, 1175,1201, east bank up ..1172,1119, 1165,1116, 1164,1119, west bank down
w13=run('wall-13','1164,1119','1172,1203'); e13=run('wall-13','1176,1196','1172,1119')
c=run('wall-10','1181,1203','1183,1197')
A=a+w13+c+e13
w9=run('wall-9','1224,1268','1235,1363'); e9=run('wall-9','1240,1356','1227,1262')
w8=run('wall-8','1244,1364','1262,1384'); e8=run('wall-8','1268,1385','1247,1356')
w7=run('wall-7','1262,1391','1259,1436'); x7=run('wall-7','1259,1436','1268,1394')
B=e9+[q for q in w9 if q not in e9]+w8+w7+x7[1:]+e8
old={i:d(i) for i in ('wall-7','wall-8','wall-9','wall-10','wall-11','wall-13')}
sub(old['wall-11'],path(A),2); sub(old['wall-9'],path(B),2)
for i in ('wall-7','wall-8','wall-10','wall-13'):
    rm(i); sub(' '+old[i],'')
open(p,'w').write(s); print(path(A)); print(path(B))
