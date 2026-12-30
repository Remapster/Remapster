import re,json
p='out/drawing.svg';s=open(p).read()
old='1360,853 L1381,860 L1379,864 L1380,869 L1360,875'
new='1360,853 L1385,857 L1396,856 L1406,857 L1412,857 L1416,863 L1415,868 L1406,871 L1396,871 L1385,871 L1360,875'
print(s.count(old)); s=s.replace(old,new)
hole=' M1403,868 L1406,857 L1412,857 L1416,863 L1415,868 L1406,871Z'; print(s.count(hole)); s=s.replace(hole,'')
s=re.sub(r'<path id="wall-tfe06f"[^>]*/>\n','',s)
B=json.load(open('scratch/banks.json'))
import math
def join(i,j):
    a,b=B[i],B[j]
    c=[(math.dist(x[-1],y[0]),x+y) for x in(a,a[::-1]) for y in(b,b[::-1])]
    return min(c)[1]
G=[B[4],join(5,6),join(7,8),B[9],join(12,13),join(14,15),B[17],B[18],B[19],B[20],join(21,22),join(23,24),B[25],B[26],join(27,28),join(29,30),B[31],join(32,33),join(34,35),join(36,37)]
G.append([[755,886],[760,885],[764,881],[772,880],[780,878],[788,881],[792,882],[800,880],[808,881],[816,883]])
G.append([[979,1481],[983,1482],[987,1486],[991,1488],[998,1487],[1004,1485],[1010,1485]])
o=''
for n,g in enumerate(G):
    o+='<path id="ledge-%d" class="rm-s-wall" data-layer="walls" d="M%s"/>\n'%(302+n,' L'.join('%d,%d'%tuple(q) for q in g)); print(302+n,g[0],g[-1])
k=s.index('</g>\n<g id="exits"');s=s[:k]+o+s[k:]
open(p,'w').write(s)
