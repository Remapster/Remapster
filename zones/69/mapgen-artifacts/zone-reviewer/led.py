import json,glob
from PIL import Image
# map, axis of travel, line pos, lateral range
L=[(1,'x',870,1003,1046),(1,'x',1193,1106,1134),(1,'x',983,1172,1200),(1,'y',1062,1064,1110),(4,'x',917,724,750),(4,'y',1064,1044,1072),(6,'x',1320,915,942),(6,'x',1114,998,1050),(8,'x',1320,916,942),(8,'x',1003,788,812),(3,'y',805,1066,1116),(3,'y',997,996,1046),(3,'y',922,1186,1240),(7,'x',924,873,918),(7,'x',1129,914,942),(7,'y',1047,914,942),(7,'x',1049,1172,1200),(10,'x',1015,914,942),(10,'x',969,1042,1070)]
def rings(m):
    o=[]
    for f in json.load(open(f"maps/{m}/walkable.geojson"))["features"]:
        g=f["geometry"]; ps=[g["coordinates"]] if g["type"]=="Polygon" else g["coordinates"]
        o+=[(p,f["properties"]["h"]) for p in ps]
    return o
def inr(x,y,r):
    c=False
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
for m,ax,p,a,b in L:
    R=rings(m); f=sorted(glob.glob(f"maps/{m}/heightmap.*.webp"))[0]
    d=json.load(open(f[:-4]+"json")); im=Image.open(f).convert("RGBA"); s=d["range"]["yalm_per_step"]
    out=[]
    for t in range(a,b+1,3):
        q=[(p+k/2,t) if ax=='x' else (t,p+k/2) for k in range(-24,25)]
        h=[im.getpixel((int(2*x),int(2*y)))[0]*s for x,y in q]
        tot=max(h[:10])-0 ; 
        step=max(abs(h[i+3]-h[i]) for i in range(len(h)-3)) # per 1.5px=0.94y
        w=sum(any(inr(x,y,pp[0]) and not any(inr(x,y,z) for z in pp[1:]) for pp,_ in R) for x,y in q)
        out.append(f"{t}:{step:.1f}/{49-w}")
    print(m,ax,p,' '.join(out))
