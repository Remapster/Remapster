import re,base64,io
from PIL import Image
s=open('map.svg').read()
m=re.search(r'<mask id="rm-drops".*?<image x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)".*?base64,([^"]+)"',s,re.S)
x,y,w,h=[float(v)*4 for v in m.groups()[:4]]
im=Image.open(io.BytesIO(base64.b64decode(m.group(5)))).convert('L')
print(x,y,w,h,im.size)
def at(px,py): return im.getpixel((int((px-x)/w*im.width),int((py-y)/h*im.height)))
for n,pts in {"l11":[(748,884),(755,892),(760,902),(768,914),(776,926)],"l1":[(888,625),(882,640),(900,605),(890,636)],"l8":[(1030,1010),(1050,1030),(1020,1018)],"l9":[(1120,1392),(1135,1404),(1155,1414),(1168,1422)]}.items():
  print(n,[at(*p) for p in pts])
