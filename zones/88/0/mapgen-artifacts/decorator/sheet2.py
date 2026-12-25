import glob
from PIL import Image
f=sorted(glob.glob('scratch/r1/*.png')); W=Image.new('RGB',(1140,1300))
for i,p in enumerate(f):
    print(p); W.paste(Image.open(p).convert('RGB').resize((560,640)),(i%2*570,i//2*650))
W.save('scratch/r1.png')
