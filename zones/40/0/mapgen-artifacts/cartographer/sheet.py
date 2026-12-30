from PIL import Image
import sys
o,*f=sys.argv[1:]
s=Image.new('RGB',(1600,600*((len(f)+1)//2)))
for i,x in enumerate(f): s.paste(Image.open(x).convert('RGB').resize((800,600)),(800*(i%2),600*(i//2)))
s.save(o)
