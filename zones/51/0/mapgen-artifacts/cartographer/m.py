from PIL import Image
import glob
f=[g for k in ('1180-890','1245-990','960-1370','862-1405') for g in glob.glob(f'views/height-overlay.L0-{k}*.png')]
I=[Image.open(x).convert('RGB') for x in f];s=Image.new('RGB',(sum(i.width for i in I),max(i.height for i in I)));x=0
for i in I: s.paste(i,(x,0));x+=i.width
s.save('scratch/ponds.png');print(s.size)
