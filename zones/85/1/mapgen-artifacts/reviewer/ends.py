import re,subprocess
from PIL import Image,ImageDraw
s=open('drawing.svg').read(); T=[]
for m in re.finditer(r'<path id="([^"]+)" class="rm-s-water_edge"[^>]* d="([^"]+)"',s):
    p=re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])
    for q in (p[0],p[-1]): T.append((m[1],round(float(q[0])),round(float(q[1]))))
print(len(T)); W=160; C=8
im=Image.new('RGB',(C*W,((len(T)+C-1)//C)*(W+14)),'white'); d=ImageDraw.Draw(im)
for i,(n,x,y) in enumerate(T):
    r=subprocess.run(['./xi','crop','85/1','0',f'{x-6},{y-6}',f'{x+6},{y+6}','--zoom','13','--maps','map'],capture_output=True,text=True)
    f=re.search(r'(/\S+\.png)',r.stdout)
    if not f: print(n,r.stdout,r.stderr);continue
    X,Y=(i%C)*W,(i//C)*(W+14)
    im.paste(Image.open(f[1]).convert('RGB').resize((156,156)),(X,Y+14)); d.text((X+2,Y+1),f'{n} {x},{y}',fill='black')
im.save('scratch/ends.png')
