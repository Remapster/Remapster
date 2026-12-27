from PIL import Image, ImageDraw
import glob,os
f=sorted(glob.glob('views/d/*.png')); f=[x for x in f if 'sheet' not in x]
W=4; s=Image.new('RGB',(W*480,(len(f)+W-1)//W*380))
for i,x in enumerate(f):
    im=Image.open(x).convert('RGB').resize((480,360)); X,Y=i%W*480,i//W*380
    s.paste(im,(X,Y+20)); ImageDraw.Draw(s).text((X+4,Y+4),os.path.basename(x),fill='white')
s.save('views/d/sheet.png')
