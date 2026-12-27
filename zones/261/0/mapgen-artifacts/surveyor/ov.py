import re
from PIL import Image,ImageDraw
def lines(p):
    return re.findall(r'\bd="([^"]+)"',open(p).read())
base=Image.open('walkable.floor-L0.png').convert('RGBA')
bg=Image.new('RGB',base.size,'white')
bg.paste(base.convert('RGB'),(0,0),base.getchannel('A'))
bg=Image.blend(bg,Image.new('RGB',bg.size,'white'),.6)
box=(560,600,1560,1500)
out=[]
for f in ('views/walls-all.svg','scratch/w14.svg'):
    im=bg.crop(box).resize((2000,1800)); d=ImageDraw.Draw(im)
    for s in lines(f):
        for sub in re.split('(?=M)',s):
            n=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
            pts=[((n[i]-560)*2,(n[i+1]-600)*2) for i in range(0,len(n)-1,2)]
            if len(pts)>1: d.line(pts,fill=(200,0,120),width=3)
    out.append(im)
out[0].save('scratch/ovd.png');out[1].save('scratch/ov14.png')
