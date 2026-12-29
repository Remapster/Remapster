from PIL import Image, ImageDraw
import glob
fs=['scratch/base.png']+sorted(glob.glob('scratch/try-*.png'))
o=Image.new('RGB',(4*430,2*500),'white'); d=ImageDraw.Draw(o)
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); print(f,im.size)
    x,y=(i%4)*430,(i//4)*500
    o.paste(im.crop((495,560,705,795)).resize((420,470),0),(x,y+15)); d.text((x+5,y+2),f,fill='black')
o.save('views/tries.png')
