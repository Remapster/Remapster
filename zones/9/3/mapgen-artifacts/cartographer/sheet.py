import sys
from PIL import Image
out,cols,*fs=sys.argv[1:]
cols=int(cols); ims=[Image.open(f).convert('RGB').resize((800,600)) for f in fs]
s=Image.new('RGB',(800*cols,600*((len(ims)+cols-1)//cols)))
for i,m in enumerate(ims): s.paste(m,(i%cols*800,i//cols*600))
s.save(out)
