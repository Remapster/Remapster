import glob
from PIL import Image
f=sorted(glob.glob('scratch/t/*.png')); W=Image.new('RGB',(1240,930))
for i,p in enumerate(f):
    W.paste(Image.open(p).convert('RGB').resize((300,300)),(i%4*310,i//4*310))
W.save('scratch/tow.png')
