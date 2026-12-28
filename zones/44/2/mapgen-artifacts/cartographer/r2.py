import re,json
from shapely.geometry import LineString,Polygon
f=[x for x in re.findall(r'\{"id": "F007".*',open('START.md').read())][0]
t=json.loads(f)['text']
new=re.findall(r'M\d+,\d+(?: L\d+,\d+)+',t); print(len(new))
ids=['wall-54','wall-55','wall-56','wall-57','wall-58','wall-59','wall-60']
p='out/drawing.svg';s=open(p).read()
for i,d in zip(ids,new):
    old=re.search(r'id="%s" [^>]*? d="([^"]+)"'%i,s)[1]
    P=lambda d:[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',d)]
    a,b=P(old),P(d); print(i,'ends old',a[0],a[-1],'new',b[0],b[-1],'simple',LineString(b).is_simple,len(a),'->',len(b))
    s=s.replace('d="%s"'%old,'d="%s"'%d)
for i in('wall-69','wall-70'): s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1
open(p,'w').write(s)
W={m[0]:LineString(P(m[2])) for m in re.findall(r'<path id="([^"]+)" ([^>]*?) d="([^"]+)"',s) if len(P(m[2]))>1}
F={k:Polygon(P(re.search('id="%s"[^>]*? d="([^"]+)"'%k,s)[1])) for k in W if k.startswith('floor')}
for i in ids:
    for k,l in W.items():
        if k!=i and k.startswith('wall'):
            d=W[i].distance(l)
            if d<7: print(i,k,round(d,1),W[i].intersection(l).wkt[:60])
    for k,q in F.items():
        if W[i].intersection(q).length>1: print('OVER FLOOR',i,k,round(W[i].intersection(q).length,1))
