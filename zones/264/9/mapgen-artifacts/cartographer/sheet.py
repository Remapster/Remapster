from PIL import Image,ImageDraw
import glob
f=sorted(glob.glob('scratch/v_*.png'));W=Image.new('RGB',(1920,480*4))
for i,p in enumerate(f):
    im=Image.open(p).convert('RGB');ImageDraw.Draw(im).text((5,5),p,fill=(255,0,0));W.paste(im,(i%3*640,i//3*480))
W.save('scratch/sheet.png')
