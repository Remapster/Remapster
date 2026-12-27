from PIL import Image
import glob
fs=sorted(glob.glob('views/sheet-*x8.png'))
W=[Image.open(f).convert('RGB') for f in fs]
x=y=h=0
im=Image.new('RGB',(3000,2900),'white')
for w in W:
    if x+w.width>3000: x=0;y+=h+10;h=0
    im.paste(w,(x,y)); x+=w.width+10; h=max(h,w.height)
im.crop((0,0,3000,min(2900,y+h))).resize((2000,int(min(2900,y+h)*2/3))).save('scratch/m.png')
