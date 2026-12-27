import re
from PIL import Image,ImageDraw
s=open('views/walls-all.svg').read()
t=Image.open('views/mines-tex-172-185-140.png').convert('RGB')
W=1500;k=W/560;ox,oy=688,740
im=Image.new('RGB',(W,W),'white');d=ImageDraw.Draw(im)
n=0
for m in re.finditer(r'<path[^>]*?\sd="([^"]+)"',s):
    for sub in re.split(r'(?=M)',m[1]):
        p=[float(x) for x in re.findall(r'-?[\d.]+',sub)]
        q=[((p[i]-ox)*k,(p[i+1]-oy)*k) for i in range(0,len(p)-1,2)]
        if 'Z' in sub or 'z' in sub: q.append(q[0])
        if len(q)>1:
            n+=1;d.line(q,fill='black',width=3)
            for e in (q[0],q[-1]): d.ellipse([e[0]-5,e[1]-5,e[0]+5,e[1]+5],outline='red',width=2)
print(n);im.save('views/zoom.png')
