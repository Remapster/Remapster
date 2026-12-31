import glob
from PIL import Image
f=sorted(glob.glob('views/v_*.png'));W=Image.new('RGB',(1920,1440))
for i,x in enumerate(f[:9]): W.paste(Image.open(x).convert('RGB').resize((640,480)),(i%3*640,i//3*480)); print(i,x)
W.save('scratch/m.png')
