import re,base64,io
from PIL import Image
s=open('map.svg').read()
m=re.search(r'<mask id="rm-drops".*?<image x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)".*?base64,([^"]+)"',s,re.S)
x,y,w,h=[float(v)*4 for v in m.groups()[:4]]
im=Image.open(io.BytesIO(base64.b64decode(m.group(5)))).convert('L')
print(x,y,w,h,im.size)
def at(px,py): return im.getpixel((int((px-x)/w*im.width),int((py-y)/h*im.height)))
for n,pts in {"l1":[(912,612),(907,616),(902,622),(897,628),(893,634),(890,642),(886,650),(880,658)]}.items():
  print(n,[at(*p) for p in pts])
