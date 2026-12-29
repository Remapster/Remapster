import json,sys
from PIL import Image,ImageDraw,ImageEnhance
g=Image.open('gamemap.webp').convert('RGB').resize((2048,2048),3)
g=ImageEnhance.Contrast(g).enhance(1.9)
im=g.crop((320,480,1720,1880)); d=ImageDraw.Draw(im)
for i,(x,y) in enumerate(json.load(open(sys.argv[1]))): d.ellipse([x-323,y-483,x-317,y-477],fill='red')
im.save('scratch/plot.png')
