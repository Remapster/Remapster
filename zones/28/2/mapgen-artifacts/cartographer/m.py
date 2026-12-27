import sys
from PIL import Image,ImageDraw
fs=sys.argv[2:]
W=Image.new('RGB',(640*3,480*((len(fs)+2)//3)))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((640,480));ImageDraw.Draw(im).text((5,5),f.split('/')[-1],fill='red');W.paste(im,(640*(i%3),480*(i//3)))
W.save(sys.argv[1])
