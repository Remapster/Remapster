from PIL import Image
im=Image.open('gamemap.webp').convert('RGB')
# mean colours: hollow interiors vs neighbours (px/4)
for n,(x0,y0,x1,y1) in {'N hollow':(263,225,267,234),'E chamber hollow':(322,382,328,394),'W chamber hollow':(312,390,316,397),'floor':(290,380,300,400),'floor2':(240,226,256,236),'rock':(285,225,300,245),'rock2':(90,300,110,320)}.items():
    p=[im.getpixel((x,y)) for x in range(x0,x1) for y in range(y0,y1)]
    m=[sum(c)/len(p) for c in zip(*p)]
    print(n,[round(v) for v in m],'g-r',round(m[1]-m[0],1),'g-b',round(m[1]-m[2],1))
# greenest areas anywhere
import collections
c=collections.Counter()
for y in range(20,492):
  for x in range(20,492):
    r,g,b=im.getpixel((x,y))
    if g-r>-6: c[(x//8*8,y//8*8)]+=1
print([k for k in c.most_common(40)])
