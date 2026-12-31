from PIL import Image
import glob
f=sorted(glob.glob('scratch/t-*.png'));print(f)
s=Image.new('RGB',(330*len(f),320))
for i,x in enumerate(f): s.paste(Image.open(x).convert('RGB'),(330*i,0))
s.save('scratch/s2.png')
