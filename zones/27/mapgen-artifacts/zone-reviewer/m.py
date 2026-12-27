import sys
from PIL import Image
import glob
fs=[l.strip() for l in open('scratch/l.txt')]
W=Image.new('RGB',(5*640,2*480))
for i,f in enumerate(fs): W.paste(Image.open(f).convert('RGB').resize((640,480)),(i%5*640,i//5*480))
W.save('scratch/m.png')
