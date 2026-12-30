from PIL import Image
import glob
fs=sorted(glob.glob('views/map-*-x8-ruler.png'))
ims=[Image.open(f).convert('RGB') for f in fs]
W=560*4; x=y=h=0; S=Image.new('RGB',(W,2000),'white')
for f,i in zip(fs,ims):
    if x+i.width>W: x=0;y+=h;h=0
    S.paste(i,(x,y)); x+=i.width; h=max(h,i.height)
S.crop((0,0,W,y+h)).save('scratch/sheet.png')
