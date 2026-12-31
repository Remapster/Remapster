import re
from PIL import Image, ImageDraw, ImageEnhance
im=Image.open('texturemap.clearing.webp').convert('RGB'); print(im.size)
s=im.size[0]/2048
im=im.crop([int(440*s),int(380*s),int(1540*s),int(1500*s)]).resize((1650,1680))
im=ImageEnhance.Brightness(im).enhance(1.7)
d=ImageDraw.Draw(im)
t=open('decor.svg').read()
for i,c in (('wood-bush-north-east','red'),('wood-bush-south-west','cyan'),('wood-bush-south','yellow'),('wood-bamboo','white')):
    p=re.search('id="%s"[^>]* d="([^"]*)"'%i,t).group(1)
    for sub in p.split('Z'):
        n=[float(x) for x in re.findall(r'-?[\d.]+',sub)]
        if n:
            q=[((n[k]-440)*1.5,(n[k+1]-380)*1.5) for k in range(0,len(n),2)]
            d.line(q+[q[0]],fill=c,width=4)
im.save('scratch/overlay.png')
