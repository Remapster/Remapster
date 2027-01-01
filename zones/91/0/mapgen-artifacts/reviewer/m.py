from PIL import Image
import glob
fs=sorted(glob.glob('scratch/gates/sheet*.png'))
ims=[Image.open(f).convert('RGB') for f in fs]
# map panel only + texture
W=Image.new('RGB',(2400,1300))
for i,im in enumerate(ims):
    print(fs[i])
    c=im.crop((0,0,im.width//2,im.height//2+20)).resize((600,640)); W.paste(c,((i%4)*600,(i//4)*650))
W.save('views/gatesmap.png')
