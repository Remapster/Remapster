import re
from PIL import Image,ImageDraw
im=Image.new('RGB',(1500,1000),'white');d=ImageDraw.Draw(im)
for i in range(6):
    s=open(f'scratch/y{i+1}.svg').read()
    ox=i%3*500;oy=i//3*480;d.text((ox+5,oy+5),str(i+1),fill='black')
    for m in re.findall(r' d="([^"]+)"',s):
      pts=[(ox+10+(float(a)-828)*4.8,oy+40+(float(b)-702)*4.8) for a,b in re.findall(r'([\d.]+),([\d.]+)',m)]
      d.line(pts+([pts[0]] if 'Z' in m else []),fill='red',width=2)
im.save('scratch/cmp2.png')
