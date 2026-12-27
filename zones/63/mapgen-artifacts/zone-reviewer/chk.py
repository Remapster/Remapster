import re,glob
from PIL import Image,ImageDraw
src=open('scratch/out.py').read(); M=eval(re.search(r'^M=(\{.*?\]\]\})',src,re.S|re.M)[1])
O={3:(700,700,1260,1380),5:(700,580,1360,1480),6:(580,660,1340,1360),9:(600,560,1400,1500)}
ims=[]
for m,o in O.items():
    f=[g for g in glob.glob(f'maps/{m}/views/texture*x1.png') if '-'.join(map(str,o)) in g][0]
    im=Image.open(f).convert('RGB')
    for b in M[m]:
        c=im.crop((b[0]-o[0]-8,b[1]-o[1]-8,b[2]-o[0]+8,b[3]-o[1]+8)); c=c.resize((c.width*5,c.height*5))
        ImageDraw.Draw(c).rectangle((40,40,c.width-40,c.height-40),outline=(0,0,255)); ims.append(c)
S=Image.new('RGB',(1300,800),'white');x=y=0
for c in ims:
    if x+c.width>1300: x=0;y+=195
    S.paste(c,(x,y)); x+=c.width+5
S.save('scratch/chk.png')
