import sys
from PIL import Image
n=sys.argv[2:];W=[Image.open(f"views/v/{x}.png") for x in n]
s=Image.new("RGB",(1600,600*((len(n)+1)//2)))
for i,w in enumerate(W): s.paste(w,(800*(i%2),600*(i//2)))
s.save(sys.argv[1])
