import json,math
def sd(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy)))
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
def cross(a,b,c,d):
    o=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    return o(a,b,c)*o(a,b,d)<0 and o(c,d,a)*o(c,d,b)<0
B={"slab":[(1200,1144),(1207,1143),(1219,1151),(1213,1156)],"block":[(1192,1147),(1199,1149),(1196,1161),(1189,1159)],"column":[(1202,1155),(1208,1154),(1210,1161),(1204,1161)],"stone":[(1180,1161),(1181,1157),(1185,1157),(1185,1161)]}
L={"now":[(1201,1139),(1195,1154),(1184,1165)],"bend":[(1192,1139),(1186,1147),(1175,1155),(1175,1165)],"straight":[(1191,1139),(1169,1165)]}
for n,l in L.items():
    for k,p in B.items():
        d=9e9
        for a,b in zip(l,l[1:]):
            for c,e in zip(p,p[1:]+p[:1]):
                d=min(d,0 if cross(a,b,c,e) else min(sd(c,a,b),sd(e,a,b),sd(a,c,e),sd(b,c,e)))
        print(n,k,round(d,1))
for f in("walkable","reachable"):
    for ft in json.load(open(f+".geojson"))["features"]:
        g=ft["geometry"]
        polys=g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]] if g["type"]=="Polygon" else []
        for q in polys:
            xs=[c[0] for c in q[0]];ys=[c[1] for c in q[0]]
            if max(xs)>1180 and max(ys)>1138 and min(xs)<1282: print(f,ft["properties"],[min(xs),min(ys),max(xs),max(ys)],"near heap:",[[c for c in r if 1176<c[0]<1236 and 1136<c[1]<1168] for r in q])
