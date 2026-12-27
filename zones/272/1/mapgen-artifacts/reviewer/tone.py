import re
from PIL import Image,ImageDraw
s=open('map.svg').read()
i=s.find('id="tone.L0.b0"'); d=re.search(r' d="([^"]*)"',s[i:])[1]
print(len(d), set(re.findall('[A-Za-z]',d)), d.count('M'))
im=Image.new('1',(2048,2048))
from PIL import ImageChops
for sub in d.split('M')[1:]:
    n=[float(v)*4 for v in re.findall(r'-?\d+\.?\d*',sub)]
    p=list(zip(n[::2],n[1::2]))
    if len(p)<3: continue
    print('sub',len(p),[round(f(c)) for c in (n[::2],n[1::2]) for f in (min,max)])
    t=Image.new('1',(2048,2048)); ImageDraw.Draw(t).polygon(p,fill=1); im=ImageChops.logical_xor(im,t)
im.convert('L').resize((1024,1024)).save('scratch/tone.png')
m=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for x,y in [(670,920),(540,1100),(800,1160),(609,1225),(780,1055),(850,1000),(1010,870),(1270,880),(1200,700),(1380,600),(1020,1130),(1270,1130),(1000,1250),(1130,1480),(1400,1500),(830,1460),(890,800),(1460,470)]:
    print((x,y),'band' if im.getpixel((x,y)) else '-',m.getpixel((x-64,y-64)))
