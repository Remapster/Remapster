import os,json
from PIL import Image
n=["a1","a2","b1","b2","c1","c2","d1","d2"]
im=Image.new("RGB",(2560,960))
for i,k in enumerate(n):
    p=f"views/g_{k}.png"
    if os.path.exists(p): im.paste(Image.open(p).convert("RGB"),((i%4)*640,(i//4)*480))
im.save("views/grid.png")
from shapely.geometry import shape,Point
for f in ("reachable.geojson","walkable.geojson"):
    d=json.load(open(f))
    for p in [(700,512),(767,513),(770,590),(1080,1470),(1140,1518),(1180,1540),(1110,1512),(1521,1131),(1521,1160),(1521,1100),(1465,1043)]:
        print(f,p,[str(x["properties"])[:200] for x in d["features"] if x["geometry"] and shape(x["geometry"]).buffer(0).contains(Point(p))][:2])
