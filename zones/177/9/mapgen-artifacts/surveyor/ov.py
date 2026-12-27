import re
from PIL import Image,ImageDraw
W=[]
for n in ('box','c225'):
    f=Image.open('walkable.floor-L0.png').convert('RGBA');bg=Image.new('RGBA',f.size,'white');bg.alpha_composite(f)
    b=(820,680,1240,1330);im=bg.crop(b).resize((840,1300)).convert('RGB');d=ImageDraw.Draw(im)
    for m in re.finditer(r'<path([^>]*) d="([^"]*)"',open(f'scratch/{n}.svg').read()):
        p=[((float(x)-b[0])*2,(float(y)-b[1])*2) for x,y in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
        if 'Z' in m[2]: p.append(p[0])
        d.line(p,fill='red' if 'cliff' in m[1] else 'magenta',width=3)
    W.append(im)
o=Image.new('RGB',(1690,1300),'white');o.paste(W[0],(0,0));o.paste(W[1],(850,0));o.save('scratch/ov.png')
