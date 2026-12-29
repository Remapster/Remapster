import re
from PIL import Image,ImageDraw
im=Image.open('views/caverns-tex-185-170-145-filter-dark.png').convert('RGB');print(im.size)
# plot area measured from the gridlines: u 192 at x 91, 320 at x 1151; v 176 at y 83, 304 at y 1143
k=1060/128
im=im.resize((im.width*1,im.height*1));d=ImageDraw.Draw(im)
def P(x,y): return (91+(x/4-192)*k,83+(y/4-176)*k)
for f,c in(('scratch/walls-cut3.svg',(0,160,255)),('views/walls-all.svg',(255,0,220))):
  for p in re.findall(r'\sd="([^"]+)"',open(f).read()):
    for sub in re.split(r'(?=M)',p):
      n=[float(v) for v in re.findall(r'-?\d+\.?\d*',sub)]
      if len(n)>3: d.line([P(*q) for q in zip(n[::2],n[1::2])],fill=c,width=2)
im.save("scratch/ov.png")
