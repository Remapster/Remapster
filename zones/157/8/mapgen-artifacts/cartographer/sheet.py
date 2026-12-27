import glob
from PIL import Image
fs=sorted(glob.glob('views/view_*.png'))
W=600;ims=[]
for f in fs:
    i=Image.open(f).convert('RGB');i.thumbnail((W,W));ims.append(i);print(f)
c=3;r=(len(ims)+c-1)//c
s=Image.new('RGB',(W*c,W*r))
for n,i in enumerate(ims): s.paste(i,((n%c)*W,(n//c)*W))
s.save('scratch/sheet.png')
