import re
from PIL import Image,ImageDraw
W=Image.new('RGB',(1500,900),'white');D=ImageDraw.Draw(W)
for i,n in enumerate(['2','3','3.4','5','7','try','city']):
    ox,oy=i%3*500,i//3*300; D.text((ox+5,oy+5),n,fill='red')
    for d in re.findall(r' d="([^"]+)"',open(f'scratch/w{n}.svg').read()):
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
        q=[((x-1270)*3.3+ox+5,(y-1015)*3.3+oy+5) for x,y in p]
        if 'Z' in d: q.append(q[0])
        if len(q)>1: D.line(q,fill='black',width=2)
W.save('scratch/w.png')
