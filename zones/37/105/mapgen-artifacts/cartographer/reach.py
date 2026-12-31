import json
from shapely.geometry import shape, Point
for f in ("reachable.geojson","walkable.geojson"):
    d=json.load(open(f)); print(f,len(d["features"]))
    fs=[(shape(x["geometry"]),x["properties"]) for x in d["features"]]
    for g,p in fs[:3]: print({k:p[k] for k in list(p)[:12]})
    for n,pt in dict(cor=(864,1100),ramp=(864,1181),disc=(864,1236),shaft=(864,1190),nw=(815,1180),w=(795,1230),sw=(825,1290),s=(850,1305),ne=(913,1180),e=(933,1230),niche=(713,788),room=(768,788),E_disc=(1184,1236),E_ramp=(1184,1181),E_nw=(1135,1180),E_w=(1115,1230),E_s=(1170,1305),bay=(950,800),way=(950,884),left=(836,1160)).items():
        print(n,[(p.get("level"),p.get("id"),p.get("h"),p.get("reach"),p.get("doubtful")) for g,p in fs if g.contains(Point(pt))])
