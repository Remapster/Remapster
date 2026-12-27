import math,pathlib
from PIL import Image,ImageDraw
R=pathlib.Path(__file__).resolve().parent.parent
im=Image.open(R/'views/map-1168-1040-1280-1168-x8.png').convert('RGB'); out=Image.new('RGB',(896*2,1024))
B=[(8,26),(14.3,24.3),(27,21.7),(40,20),(53,19),(66,18.9),(79,19.7),(86,20.4)]; H=[(104,24),(80,9.5),(83,19.5),(76.5,30.5)]
for k,(cx,cy,a) in enumerate([(1218,1117,138),(1221,1111,133)]):
    j=im.copy(); d=ImageDraw.Draw(j); c,q=math.cos(math.radians(a)),math.sin(math.radians(a))
    f=lambda p:((cx+(p[0]-56)*c-(p[1]-20)*q-1168)*8,(cy+(p[0]-56)*q+(p[1]-20)*c-1040)*8)
    d.line([f(p) for p in B],fill=(0,60,255),width=20); d.polygon([f(p) for p in H],fill=(0,60,255)); out.paste(j,(896*k,0))
out.save(R/'scratch/try.png')
