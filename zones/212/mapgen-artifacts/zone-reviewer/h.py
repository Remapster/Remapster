from PIL import Image
import json
for m,a,b in ((1,(838,1286),(860,1308)),(2,(932,1060),(955,1083)),(1,(1028,1094),(1050,1116)),(2,(1048,1048),(1028,1028))):
    im=Image.open(f'maps/{m}/heightmap.tunnel.webp'); j=json.load(open(f'maps/{m}/heightmap.tunnel.json'))
    lo,hi=j['height']['min'],j['height']['max']; s=im.size[0]/2048
    print(m,im.mode,im.size,lo,hi)
    for i in range(13):
        x=a[0]+(b[0]-a[0])*i/12;y=a[1]+(b[1]-a[1])*i/12
        p=im.getpixel((int(x*s),int(y*s))); g=p if isinstance(p,int) else p[0]
        print(f'  {x:.0f},{y:.0f} {lo+(hi-lo)*g/255:.2f} {p}')
