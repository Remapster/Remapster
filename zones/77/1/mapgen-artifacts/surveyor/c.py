import re
from PIL import Image,ImageDraw
im=Image.new('RGB',(1960,1960),'white');d=ImageDraw.Draw(im)
s=open('views/walls-all.svg').read()
for p in re.findall(r' d="([^"]+)"',s):
    for sub in p.split('M')[1:]:
        n=[float(x) for x in re.findall(r'-?[\d.]+',sub)]
        q=[((x-560)*2,(y-540)*2) for x,y in zip(n[::2],n[1::2])]
        if 'Z' in sub: q.append(q[0])
        d.line(q,fill='black',width=3)
im.save('scratch/walls.png')
