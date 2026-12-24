import re,json
from PIL import Image,ImageDraw
gm=Image.open('gamemap.webp').convert('RGB').resize((2048,2048),Image.LANCZOS)
fl=Image.open('walkable.floor-L0.png').convert('RGB')
def lines(f):
    s=open(f).read(); out=[]
    for d in re.findall(r'\bd="([^"]+)"',s):
        for sub in re.split(r'(?=M)',d):
            n=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
            if len(n)>=4: out.append(list(zip(n[::2],n[1::2])))
    for d in re.findall(r'points="([^"]+)"',s):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',d)]; out.append(list(zip(n[::2],n[1::2])))
    return out
box=(620,460,1500,1500)
ims=[]
for f in ('scratch/walls_drop.svg','scratch/walls_cut.svg'):
    im=Image.blend(gm,fl,0.25); d=ImageDraw.Draw(im); L=lines(f); print(f,len(L))
    for l in L: d.line(l,fill=(200,0,160),width=4)
    ims.append(im.crop(box))
w=Image.new('RGB',(ims[0].width*2+10,ims[0].height)); w.paste(ims[0],(0,0)); w.paste(ims[1],(ims[0].width+10,0)); w.save('scratch/ov.png')
