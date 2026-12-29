import json,re
from shapely.geometry import shape,LineString
from shapely.ops import unary_union
P=json.load(open("passages.json"))["passages"]
fl={}
for i in range(1,17):
    g=json.load(open(f"maps/{i}/walkable.geojson")); fl[i]=unary_union([shape(f["geometry"]).buffer(0) for f in g["features"] if f["properties"]["level"]==0])
# corridor width histogram: walkable vs drawn floor by scanning
from collections import Counter
def poly(d):
    n=[float(x) for x in re.findall(r"-?\d+\.?\d*",d)]
    from shapely.geometry import Polygon
    return Polygon(list(zip(n[::2],n[1::2]))).buffer(0)
for i in range(1,17):
    s=open(f"maps/{i}/drawing.svg").read(); D=[]
    for t in re.findall(r"<path[^>]*>",s):
        if 'data-layer="floor' in t:
            for sub in re.search(r' d="([^"]*)"',t).group(1).split("M")[1:]:
                if len(re.findall(r"\d+\.?\d*",sub))>=6: D.append(poly(sub))
    D=unary_union(D)
    def h(G):
        c=Counter()
        x0,y0,x1,y1=G.bounds
        for k in range(int(x0),int(x1),3):
            for l in (LineString([(k+.4,y0-1),(k+.4,y1+1)]),):
                r=G.intersection(l)
                for q in getattr(r,"geoms",[r]):
                    if 5<q.length<30:c[round(q.length)]+=1
        return c.most_common(3)
    print(i,"walk",h(fl[i]),"drawn",h(D),"areas",round(fl[i].area),round(D.area))
