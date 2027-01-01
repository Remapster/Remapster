import re,json
from shapely.geometry import LineString,Point,shape
from shapely.ops import unary_union
s=open('drawing.svg').read()
def g(i):
    m=re.search(r'<path[^>]*id="%s"[^>]*>'%i,s).group(0); d=re.search(r' d="([^"]*)"',m).group(1)
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',d)]
    print(i,m[:200] if 0 else d[:400]); return LineString(list(zip(n[::2],n[1::2])))
walls=re.findall(r'<path[^>]*id="(wall-[^"]*)"[^>]*',s)
W=unary_union([g(i) for i in ('wall-tc7b28','wall-tf543d','wall-t15fb1')])
A=unary_union([g(i) for i in('wall-tc7b28','wall-tf543d')]);B=g('wall-t15fb1')
R=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('reachable.geojson'))['features'] if f['properties'].get('kind')=='reachable'])
for n,w in(('ledge-1',A),('ledge-2',B)):
    L=g(n); print(n,'len',round(L.length))
    for k in range(0,int(L.length),8):
        p=L.interpolate(k); print((round(p.x),round(p.y)),'to wall',round(w.distance(p),1),'dist to reach',round(R.distance(p),1))
