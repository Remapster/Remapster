import sys,glob
from PIL import Image,ImageDraw
fs=sys.argv[2:];im=Image.new('RGB',(2100,500*((len(fs)+2)//3)))
for i,f in enumerate(fs):
  a=Image.open(glob.glob(f'views/view_{f}_*.png')[0]).convert('RGB').resize((700,500));ImageDraw.Draw(a).text((5,5),f,fill=(255,0,0));im.paste(a,(i%3*700,i//3*500))
im.save(sys.argv[1])
