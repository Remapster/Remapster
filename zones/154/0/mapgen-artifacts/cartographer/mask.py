import re,base64,io
from PIL import Image
s=open('preview/map.svg').read()
m=re.search(r'<mask id="rm-drops".*?<image x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)".*?base64,([^"]+)"',s,re.S)
x,y,w,h=[4*float(v) for v in m.groups()[:4]]
im=Image.open(io.BytesIO(base64.b64decode(m[5]))).convert('L')
print(x,y,w,h,im.size,im.getextrema())
def at(u,v):
    return im.getpixel((min(im.width-1,max(0,int((u-x)/w*im.width))),min(im.height-1,max(0,int((v-y)/h*im.height)))))
print('J-7 north to south at x 1264:',[(v,at(1264,v)) for v in range(884,924,3)])
print('I-8 west to east at y 1008:',[(u,at(u,1008)) for u in range(1150,1200,4)])
