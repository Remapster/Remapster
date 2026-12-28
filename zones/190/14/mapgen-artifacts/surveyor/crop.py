import sys
from PIL import Image,ImageDraw
fs=sys.argv[2:];W=600;H=750
o=Image.new('RGB',(W*3,(H+20)*((len(fs)+2)//3)),'white');d=ImageDraw.Draw(o)
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB');s=im.size[0]/512
    c=im.crop([int(v*s) for v in (136,203,168,243)]).resize((W,H),0)
    x,y=i%3*W,i//3*(H+20);o.paste(c,(x,y+20));d.text((x+5,y+4),f,fill='black')
o.save(sys.argv[1])
