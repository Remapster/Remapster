import json,glob,sys
from PIL import Image,ImageDraw
R={m['map'].split('/')[1]:m['world_to_px'] for m in json.load(open('round.json'))['maps']}
import re
def load(i,k='map'):
    f=[f for f in glob.glob(f'maps/{i}/views/{k}-*x2.png')][0]
    x,y=map(int,re.search(r'-(\d+)-(\d+)-\d+-\d+-x2',f).groups()); return Image.open(f).convert('RGB'),x,y
M={i:load(i) for i in R}
P=[p for p in json.load(open('passages.json'))['passages'] if p['kind']=='door']
rows=[]
def cut(i,at):
    im,ox,oy=M[i]; w=R[i]; x=w['x'][0]*at[0]+w['x'][1]; y=w['y'][0]*at[1]+w['y'][1]
    c=im.crop((int((x-ox)*2-150),int((y-oy)*2-150),int((x-ox)*2+150),int((y-oy)*2+150)))
    d=ImageDraw.Draw(c); d.ellipse((147,147,153,153),outline='red'); d.text((4,4),f'map {i} ({x:.0f},{y:.0f})',fill='blue'); return c
for p in P:
    rows.append((p,[cut(str(m),p['at']) for m in p['maps'] if m]))
two=[r for r in rows if len(r[1])==2]; one=[r for r in rows if len(r[1])==1]
W=3; H=-(-len(two)//W)
S=Image.new('RGB',(W*620,H*320),'white'); d=ImageDraw.Draw(S)
for n,(p,c) in enumerate(two):
    X,Y=n%W*620,n//W*320; S.paste(c[0],(X,Y+14));S.paste(c[1],(X+305,Y+14)); d.text((X,Y),p.get('box',''),fill='red')
S.save('scratch/two.png')
S=Image.new('RGB',(5*310,-(-len(one)//5)*320),'white'); d=ImageDraw.Draw(S)
for n,(p,c) in enumerate(one):
    X,Y=n%5*310,n//5*320; S.paste(c[0],(X,Y+14)); d.text((X,Y),p.get('box',''),fill='red')
S.save('scratch/one.png'); print(len(two),len(one))
