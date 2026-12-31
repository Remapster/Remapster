import re,base64,io
from PIL import Image
s=open('map.svg').read()
m=re.search(r'<mask id="rm-drops".*?<image x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)".*?base64,([^"]+)"',s,re.S)
x,y,w,h=[float(v)*4 for v in m.groups()[:4]]
im=Image.open(io.BytesIO(base64.b64decode(m.group(5)))).convert('L')
print(x,y,w,h,im.size)
def at(px,py): return im.getpixel((int((px-x)/w*im.width),int((py-y)/h*im.height)))
for n,pts in {'ledge-11 low side':[(748,884),(755,892),(760,902),(768,914),(776,926)],'ledge-1 low side':[(888,625),(882,640),(900,605)],'ledge-8 low side':[(1030,1010),(1050,1030)]}.items():
  print(n,[at(*p) for p in pts])
