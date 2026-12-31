import re,base64,io
from PIL import Image
s=open('map.svg').read()
def mask(i):
    m=re.search(r'<mask id="%s".*?</mask>'%i,s,re.S).group(0)
    a=re.search(r'<image x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',m)
    im=Image.open(io.BytesIO(base64.b64decode(re.search(r'base64,([^"]+)',m).group(1)))).convert('L')
    x,y,w,h=[float(v)*4 for v in a.groups()]
    print(i,x,y,w,h,im.size)
    return lambda u,v:(im.getpixel((int((u-x)*im.size[0]/w),int((v-y)*im.size[1]/h))) if x<=u<x+w and y<=v<y+h else None)
f=mask('rm-drops')
for v in range(936,1000,4): print(v,[f(u,v) for u in range(990,1062,5)])
g=mask('rm-tone-light')
print('cols',list(range(996,1042,3)))
for v in range(1190,1240,3): print(v,[g(u,v) for u in range(996,1042,3)])
c=Image.open('views/map-960-1088-1088-1344-x6.png').convert('RGB')
for v in range(1196,1230,3): print(v,[c.getpixel(((u-960)*6,(v-1088)*6)) for u in (998,1000,1003,1010,1030,1035)])
