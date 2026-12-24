import re
from shapely.geometry import LineString,Point
p='out/drawing.svg';s=open(p).read()
def one(a,b,n):
    global s
    c=s.count(a); assert c==n,(a,c); s=s.replace(a,b)
# floor hole and wall share the points, so both change together
one('979,905','983,906',2)
one('L970,894 L976,918','L970,894 L970,906 L975,918',2)
def d(i): return re.search(r'id="%s"[^>]* d="([^"]+)"'%i,s)[1]
a,b=d('wall-t6d981'),d('wall-t12e16')
B=re.findall(r'\d+,\d+',b); k=B.index('875,1047')
assert B[0]==re.findall(r'\d+,\d+',a)[-1]
one(f'd="{a}"','d="'+a+''.join(' L'+q for q in B[1:k+1])+'"',1)
one(f'd="{b}"','d="M'+' L'.join(B[k:])+'"',1)
open(p,'w').write(s)
