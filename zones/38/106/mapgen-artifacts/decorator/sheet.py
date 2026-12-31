import sys
from PIL import Image,ImageDraw
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);fs=sys.argv[4:]
ims=[]
for f in fs:
    i=Image.open(f).convert('RGB');i=i.resize((w,i.height*w//i.width));ImageDraw.Draw(i).text((4,4),f.split('/')[-1],fill=(255,0,0));ims.append(i)
h=max(i.height for i in ims);S=Image.new('RGB',(w*cols,h*((len(ims)+cols-1)//cols)))
for k,i in enumerate(ims):S.paste(i,(k%cols*w,k//cols*h))
S.save(out)
