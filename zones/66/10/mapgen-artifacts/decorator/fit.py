import re,math,xml.etree.ElementTree as E
from PIL import Image,ImageDraw,ImageFilter
import json
T=[(909,894),(1026,859),(1086,894),(859,1014),(1048,1032),(1093,1077),(1154,1095)]
r=E.parse("drawing.svg").getroot()
S=4;ox,oy=760,700
im=Image.new("L",(480*S,480*S))
d=ImageDraw.Draw(im)
for e in r.iter():
    if e.get("data-layer") in("walls","walls-hidden") and e.get("d"):
        for sub in e.get("d").split("M")[1:]:
            n=list(map(float,re.findall(r"-?\d+\.?\d*",sub)))
            p=[((n[i]-ox)*S,(n[i+1]-oy)*S) for i in range(0,len(n)-1,2)]
            d.line(p,fill=255,width=3*S)
px=im.load()

P=[(16,2),(20.5,12),(24,21),(27.4,31),(30.4,41),(23,43.6),(17,44),(17.4,54),(14.6,54),(15,44),(9,43.6),(1.6,41),(4.6,31),(8,21),(11.5,12)]
def pts(k):
    m=Image.new("L",(32*S+16,58*S+16)); ImageDraw.Draw(m).polygon([(x*k*S+8,y*k*S+8) for x,y in P],fill=255)
    m=m.filter(ImageFilter.MaxFilter(2*S+1)); q=m.load()
    return [((i-8)-16*k*S,(j-8)-54*k*S) for i in range(0,m.width,2) for j in range(0,m.height,2) if q[i,j]]
C={k:pts(k) for k in(1.0,.95,.9)}
def hit(cx,by,k):
    return sum(1 for a,b in C[k] if px[int((cx-ox)*S+a),int((by-oy)*S+b)])
for x,y in T:
    for k in(1.0,.95,.9):
        c=[]
        for dx in range(-24,25):
            for dy in range(-10,45):
                if math.hypot(dx,dy)<40: 
                    q=hit(x+dx,y+dy,k)
                    if q==0:c.append((round(math.hypot(dx,dy)),x+dx,y+dy))
        print((x,y),k,"at trunk hits",hit(x,y,k),"nearest clear",min(c) if c else None)
