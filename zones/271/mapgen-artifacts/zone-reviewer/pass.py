import json,subprocess,os
from PIL import Image,ImageDraw,ImageChops
R='.'
P=json.load(open(R+'/passages.json'))['passages']
base={}
for m in range(1,19):
    o=R+f'/maps/{m}/views'
    if 1:
        subprocess.run([R+'/xi','crop','271',str(m),'640,640','1344,1408','--zoom','4','--maps','map'],check=True,stdout=subprocess.DEVNULL)
    f=[x for x in os.listdir(o) if x.startswith('map-640-') and x.endswith('.png')][0]
    base[m]=Image.open(o+'/'+f).convert('RGB')
print(base[1].size)
r=56
tiles=[]
for p in P:
    a,b=p['maps']; ims=[]
    for m in (a,b):
        if m==0: continue
        x,y=p['px'][str(m)]
        im=base[m].crop(((x-r-640)*4,(y-r-640)*4,(x+r-640)*4,(y+r-640)*4))
        ims.append(im)
    if len(ims)==2: ims.append(ImageChops.multiply(*ims))
    w=Image.new('RGB',(3*300+10,330),'white'); d=ImageDraw.Draw(w)
    d.text((4,4),f"{a}/{b} {p['box']} {p['px']}",fill='black',font_size=18)
    for i,im in enumerate(ims):
        im=im.resize((296,296)); ImageDraw.Draw(im).ellipse((144,144,152,152),outline='blue')
        w.paste(im,(i*300,28))
    tiles.append(w)
for k in range(0,len(tiles),10):
    s=Image.new('RGB',(1840,1660),'white')
    for i,t in enumerate(tiles[k:k+10]): s.paste(t,((i%2)*920,(i//2)*332))
    s.save(R+f'/scratch/pass{k//10}.png')
# mosaic
M={int(e['map'].split('/')[1]):e['world_to_px'] for e in json.load(open(R+'/round.json'))['maps']}
W=Image.new('RGB',(2600,2900),(237,208,142))
for m,b in base.items():
    if m==18: continue
    im=b.resize((b.width//2,b.height//2))
    ox=int((640-M[m]['x'][1])*2+2*760); oy=int((640-M[m]['y'][1])*2+2*1050)
    t=Image.new('RGB',W.size,(255,255,255)); t.paste(im,(ox,oy)); W=ImageChops.darker(W,t)
W.save(R+'/scratch/mosaic.png')
