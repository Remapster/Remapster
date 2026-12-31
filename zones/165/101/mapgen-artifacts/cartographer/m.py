import sys
from PIL import Image
o=Image.new('RGB',(1536,1152))
for i,p in enumerate(sys.argv[1:]):
    o.paste(Image.open('views/'+p).convert('RGB').resize((768,576)) if i<4 else Image.open('views/'+p).convert('RGB').resize((768,576)),((i%2)*768,(i//2)*576))
o.save('scratch/m.png')
