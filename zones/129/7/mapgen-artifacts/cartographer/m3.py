from PIL import Image,ImageDraw
import math
o=Image.new('RGB',(1950,1300))
P=[(992,944),(1056,1168),(880,992),(944,1120),(1184,1040)]
for i,(x,y) in enumerate(P):
    im=Image.open(f'views/top{i}.png').convert('RGB').resize((650,650)); d=ImageDraw.Draw(im)
    s=325/math.tan(math.radians(65))/7/1.6 # image px per map px at floor 0, eye 7 yalm
    for k in range(-24,25,8):
        d.line((325+k*s,0,325+k*s,650),fill=(255,255,0)); d.line((0,325+k*s,650,325+k*s),fill=(0,255,255))
        d.text((327+k*s,2),str(x+k),fill='white'); d.text((2,327+k*s),str(y+k),fill='white')
    o.paste(im,((i%3)*650,(i//3)*650))
o.save('scratch/m.png')
