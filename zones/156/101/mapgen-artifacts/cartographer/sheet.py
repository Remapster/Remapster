from PIL import Image
import sys
n=sys.argv[2:]
s=Image.new('RGB',(1536,576*((len(n)+1)//2)))
for i,f in enumerate(n): s.paste(Image.open(f).convert('RGB').resize((768,576)),((i%2)*768,i//2*576))
s.save(sys.argv[1])
