from PIL import Image,ImageDraw
import glob
o=Image.new('RGB',(1640,1240));d=ImageDraw.Draw(o)
for i,n in enumerate(sorted(glob.glob('views/k*.png'))):
    x,y=(i%5)*328,(i//5)*308
    o.paste(Image.open(n).convert('RGB').resize((320,240)),(x,y+20)); d.text((x,y+4),n)
o.save('views/sheet2.png')
