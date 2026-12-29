import sys
from PIL import Image,ImageDraw
out=sys.argv[1];fs=sys.argv[2:]
n=len(fs);c=3;r=-(-n//c)
S=Image.new('RGB',(c*640,r*480))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((640,480));ImageDraw.Draw(im).text((5,5),f.split('/')[-1],fill='red')
    S.paste(im,(i%c*640,i//c*480))
S.save(out)
