from PIL import Image;import glob
f=sorted(glob.glob('scratch/v/map*.png'));x=y=h=0;W=Image.new('RGB',(1900,1500),'white')
for p in f:
    i=Image.open(p)
    if x+i.width>1900: x=0;y+=h+8;h=0
    W.paste(i,(x,y));x+=i.width+8;h=max(h,i.height)
W.save('scratch/m.png')
