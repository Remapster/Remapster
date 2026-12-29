import re,sys
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
m=open('preview/map.svg').read()
def ink(i):
    d=re.search(r'<path id="%s"[^>]*? d="([^"]*)"'%i,m)[1]
    assert not re.search('[a-zCQAHVST]',d.replace('Z','')),i
    out=[]
    for sub in d.split('M')[1:]:
        p=[(float(a)*4,float(b)*4) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        if len(p)>2: out.append(Polygon(p).buffer(0))
    return unary_union(out)
K=unary_union([ink(i) for i in 'wall-tab009 wall-te2693 wall-t7ccd8 wall-t9c383 wall-1 wall-2 wall-3 wall-4 wall-5 wall-6 wall-7'.split()])
R={'tube-west-inside':([(870,1040),(921,1040),(921,1070),(870,1070)],(895,1056)),
   'tube-east-inside':([(940,1040),(996,1040),(996,1070),(940,1070)],(968,1056))}
f='out/decor.svg'; s=open(f).read()
for i,(b,c) in R.items():
    g=[x for x in getattr(Polygon(b).difference(K),'geoms',[]) if x.contains(Point(c))][0]
    q=g.buffer(OVER:=0.45,join_style=2).simplify(0.2)
    print(i,'inner',[round(v,1) for v in g.bounds],'pts',len(q.exterior.coords)-1,
      'floor left',round(g.difference(q).area,2),'past ink',round(q.difference(g).difference(K).area,3))
    d='M'+' L'.join('%.1f,%.1f'%p for p in q.exterior.coords[:-1])+' Z'
    s=re.sub(r'(<path id="%s" [^>]*? d=")[^"]*'%i,lambda k:k[1]+d,s)
open(f,'w').write(s)
