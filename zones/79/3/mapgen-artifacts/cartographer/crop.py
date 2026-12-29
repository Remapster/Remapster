import sys,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
a=np.asarray(Image.open('gamemap.webp').convert('RGBA')).astype(float)[...,:3]
L=a.mean(2); D=np.clip((nd.gaussian_filter(L,4)-L)/25,0,1)
S=16
for i,b in enumerate(sys.argv[1:]):
    x0,y0,x1,y1=map(int,b.split(','))
    im=Image.fromarray((255-D*255).astype('uint8')).crop((x0//4,y0//4,x1//4,y1//4)).resize(((x1-x0)*3,(y1-y0)*3),3).convert('RGB')
    d=ImageDraw.Draw(im)
    for x in range(x0-x0%50+50,x1,50): d.line([((x-x0)*3,0),((x-x0)*3,im.height)],fill=(150,200,255)); d.text(((x-x0)*3+2,2),str(x),fill=(255,0,0),font_size=20)
    for y in range(y0-y0%50+50,y1,50): d.line([(0,(y-y0)*3),(im.width,(y-y0)*3)],fill=(150,200,255)); d.text((2,(y-y0)*3+2),str(y),fill=(255,0,0),font_size=20)
    im.save(f'scratch/c{i}.png')
