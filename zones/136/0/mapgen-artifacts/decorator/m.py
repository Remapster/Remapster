import sys
from PIL import Image
fs=sys.argv[2:]
W=Image.new('RGB',(1024*2,768*((len(fs)+1)//2)))
for i,f in enumerate(fs): W.paste(Image.open(f).convert('RGB').resize((1024,768)),(1024*(i%2),768*(i//2)))
W.save(sys.argv[1])
