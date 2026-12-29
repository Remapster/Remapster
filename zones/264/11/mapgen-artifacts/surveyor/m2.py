import sys
from PIL import Image
fs=sys.argv[2:]
im=Image.new('RGB',(1800,600*((len(fs)+1)//2)))
for i,f in enumerate(fs): im.paste(Image.open(f'views/{f}.png').convert('RGB').resize((900,600)),((i%2)*900,(i//2)*600))
im.save(f'views/{sys.argv[1]}.png')
