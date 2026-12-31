from PIL import Image,ImageChops,ImageDraw
a=Image.open('scratch/before.png').convert('RGB');b=Image.open('preview/map.png').convert('RGB')
k=b.width/2048
d=ImageChops.difference(a,b).convert('L').point(lambda v:255 if v>12 else 0)
print('diff px box',[v/k for v in d.getbbox()])
dr=ImageDraw.Draw(b)
# reported extents: number 9, brackets (about), signs 3 and 5
for bx in [(953,963,973,986),(975,962,993,991),(887,806,923,847),(864,1050,902,1098),(858,985,912,1021)]:
    dr.rectangle([v*k for v in bx],outline=(0,60,220),width=3)
b.crop([int(v*k) for v in (780,770,1000,1110)]).resize((880,1360)).save('scratch/west.png')
b.crop([int(v*k) for v in (1080,950,1270,1160)]).resize((950,1050)).save('scratch/east.png')
