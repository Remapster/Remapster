import re,sys
from PIL import Image,ImageDraw
t=open(sys.argv[1]).read()
im=Image.open('views/caves-tex-197.5-185-115-filter-dark.png').convert('RGB')
d=ImageDraw.Draw(im); k=1200/115
f=lambda x,y:(34+(x/4-197.5)*k,34+(y/4-185)*k)
cols=['red','blue','lime','magenta','orange','cyan','yellow']
for i,m in enumerate(re.findall(r'<path[^>]*>',t)):
    p=re.search(r'\bd="([^"]+)"',m).group(1)
    print(i,cols[i%7],m[:250])
    if re.search('[a-zCQHVSA]',p.replace('z','')): print('curves/rel!')
    for s in p.split('M')[1:]:
        n=list(map(float,re.findall(r'-?[\d.]+',s))); pts=[f(*q) for q in zip(n[::2],n[1::2])]
        if 'Z' in s: pts.append(pts[0])
        d.line(pts,fill=cols[i%7],width=3)
im.save(sys.argv[2])
