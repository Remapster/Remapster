import json,glob,re,sys
from PIL import Image,ImageDraw
org={1:(700,730),2:(760,620),3:(640,690),4:(780,740),5:(780,780),6:(680,750),7:(680,810),8:(620,780),9:(690,820),10:(700,840)}
def load(m,k):
    f=[x for x in glob.glob(f'maps/{m}/views/{k}-*x3.png') if 'sheet' not in x][0]
    return Image.open(f).convert('RGB')
c={}
def crop(m,k,cx,cy,r=60):
    if (m,k) not in c:c[m,k]=load(m,k)
    ox,oy=org[m]; im=c[m,k]
    return im.crop([int(3*(cx-r-ox)),int(3*(cy-r-oy)),int(3*(cx+r-ox)),int(3*(cy+r-oy))])
seen=[];cells=[]
for p in json.load(open('passages.json'))['passages']:
    a,b=p['maps'];x,z,h=p['at']
    if any(s[0]==(a,b) and abs(s[1]-x)+abs(s[2]-z)<50 for s in seen): continue
    seen.append(((a,b),x,z)); cells.append(p)
W=360
out=Image.new('RGB',(W*6+50,(W+30)*((len(cells)+2)//3)),'white');d=ImageDraw.Draw(out)
for i,p in enumerate(cells):
    X=(i%3)*(2*W+25);Y=(i//3)*(W+30)
    for j,m in enumerate(p['maps']):
        q=p['px'][str(m)]; out.paste(crop(m,'map',*q),(X+j*W+j*3,Y+28)); d.text((X+j*W+4,Y+6),f"map {m} at {q} {p['kind']}",fill='black',font_size=18)
out.save('scratch/pass.png');print(out.size,len(cells))
