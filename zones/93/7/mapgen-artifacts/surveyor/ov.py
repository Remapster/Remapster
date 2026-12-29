import re
from PIL import Image, ImageDraw
s=open('views/walls-all.svg').read()
g=re.split(r'<g id="walls-',s)[1:]
o=Image.new('RGB',(1400,2100),'white')
bg=Image.open('gamemap.webp').convert('RGB')
def draw(im,ch,x0,y0,k):
  d=ImageDraw.Draw(im)
  for p in re.findall(r' d="([^"]+)"',ch):
    q=[((float(a)-x0)*k,(float(b)-y0)*k) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p)]
    if 'Z' in p: q.append(q[0])
    d.line(q,fill=(224,20,180),width=3)
a=Image.open('views/bridge-tex-185-202.5-140.png').convert('RGB')
im=Image.new('RGB',(1400,1000),'white'); draw(im,g[0],750,890,2.4); o.paste(im,(0,0))
for i in (0,1):
  im=Image.new('RGB',(690,690),'white'); draw(im,g[i],910,910,4); o.paste(im,(i*700,1050))
o.save('scratch/lines.png')
