from PIL import Image,ImageDraw
import math,glob
o=Image.new('RGB',(1950,650+3*330))
P=[(880,992),(944,1120),(1184,1040)]
for i,(x,y) in enumerate(P):
    im=Image.open(f'views/top{i+2}.png').convert('RGB').resize((650,650)); d=ImageDraw.Draw(im)
    s=325/math.tan(math.radians(72.5))/4.5/1.6
    for k in range(-24,25,8):
        d.line((325+k*s,0,325+k*s,650),fill=(255,255,0)); d.line((0,325+k*s,650,325+k*s),fill=(0,255,255))
        d.text((327+k*s,2),str(x+k),fill='white'); d.text((2,327+k*s),str(y+k),fill='white')
    o.paste(im,(i*650,0))
for i,f in enumerate(sorted(glob.glob('views/side_*.png'))):
    im=Image.open(f).convert('RGB').resize((440,330)); ImageDraw.Draw(im).text((4,4),f,fill='yellow'); o.paste(im,((i%3)*650,650+(i//3)*330))
o.save('scratch/m.png')
