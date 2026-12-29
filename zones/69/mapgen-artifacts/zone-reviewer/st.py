import subprocess,json
from PIL import Image,ImageDraw
import glob
Z=2
R=json.load(open("round.json"))
off={m["folder"].split("/")[1]:(m["world_to_px"]["x"][1],m["world_to_px"]["y"][1]) for m in R["maps"]}
B={1:(710,770,1410,1320),2:(710,630,1390,1220),3:(710,640,1330,1390),4:(720,520,1270,1590),5:(710,710,1330,1340),6:(650,860,1390,1260),7:(720,710,1260,1330),8:(790,770,1390,1270),9:(690,840,1420,1260),10:(680,860,1370,1260)}
P=json.load(open("passages.json"))["passages"]
seen={}
for p in P:
    seen.setdefault((tuple(p["maps"]),p["box"]),[]).append(p)
ims={}
def im(m):
    if m not in ims:
        f=[x for x in glob.glob(f"maps/{m}/views/map-*x3.png")][0]; ims[m]=Image.open(f).convert("RGB")
    return ims[m]
tiles=[]
for (ms,box),ps in seen.items():
    w=[sum(p["at"][k] for p in ps)/len(ps) for k in (0,1)]
    t=Image.new("RGB",(620,330),"white"); d=ImageDraw.Draw(t)
    for j,m in enumerate(ms):
        ox,oy=off[str(m)]; x,y=1.6*w[0]+ox,-1.6*w[1]+oy
        b=B[m]; c=im(m).crop([int((x-50-b[0])*3),int((y-50-b[1])*3),int((x+50-b[0])*3),int((y+50-b[1])*3)])
        t.paste(c,(j*310,25)); d.text((j*310+3,5),f"map {m} {box} centre {x:.0f},{y:.0f} h{ps[0]['at'][2]}",fill="black")
    tiles.append(t)
for k in range(0,len(tiles),9):
    s=Image.new("RGB",(1870,1000),"grey")
    for n,t in enumerate(tiles[k:k+9]): s.paste(t,(n%3*624,n//3*333))
    s.save(f"scratch/pass{k//9}.png")
print(len(tiles))
