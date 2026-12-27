from PIL import Image
import json
for t in ("halls","lower-way"):
    m=json.load(open(f"heightmap.{t}.json")); print({k:v for k,v in m.items() if k not in("tiles","source")} if t=="halls" else "")
    im=Image.open(f"heightmap.{t}.webp"); print(im.size,im.mode)
g=Image.open("gamemap.webp").convert("RGBA")
for n,(x,y) in {"alcove":(700,890),"alcove2":(732,922),"floor":(760,1000),"paper":(900,980)}.items():
    print(n,g.getpixel(((x+1)//4,(y+3)//4)))
