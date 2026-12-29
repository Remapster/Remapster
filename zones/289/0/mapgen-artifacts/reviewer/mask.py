import re,base64,io
from PIL import Image
for f in('map.svg','original.svg'):
  s=open(f).read()
  for m in re.finditer(r'<mask id="([^"]*tone[^"]*)"[^>]*>(.*?)</mask>',s,re.S):
    b=re.search(r'base64,([^"]+)',m[2])
    g=re.search(r'<image x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',m[2])
    if not b: print(f,m[1],m[2][:200]);continue
    im=Image.open(io.BytesIO(base64.b64decode(b[1])));x,y,w,h=map(float,g.groups())
    pts={'NW island':(692,665),'E island':(1478,1060),'N island':(1230,585),'W island':(618,1200),'ring':(1024,830)}
    print(f,m[1],im.size,im.mode,im.getextrema(),{k:im.getpixel((int((px/4-x)/w*im.width),int((py/4-y)/h*im.height))) for k,(px,py) in pts.items()})
  print([t[:260] for t in re.findall(r'<g id="(?:terrain|shading)[^>]*>(?:<rect[^>]*>)?',s)])
  print(re.findall(r'data-[a-z-]*tone[^ >]*',s)[:5], re.findall(r'<metadata.*?</metadata>',s,re.S)[:1])
