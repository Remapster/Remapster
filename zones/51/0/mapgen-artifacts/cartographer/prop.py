import json,re,subprocess,sys
from PIL import Image,ImageDraw
t=[r['text'] for r in json.load(open('cartographer.feedback.json'))['remarks'] if r['id']=='wood-edge-walls'][0].split('Points in px:')[1]
L={}
for m in re.finditer(r'\((\d+)\) ([A-Z]-\d+): (.*?)(?=; \(\d+\) [A-Z]|$)',t,re.S):
    L[int(m[1])]=[[tuple(map(int,a)) for a in re.findall(r'\((\d+),(\d+)\)',q)] for q in m[3].split('and at the tunnel')]
json.dump(L,open('scratch/lines.json','w'))
Z=6
tiles=[]
for k,ps in L.items():
    P=[a for p in ps for a in p]
    x0=min(a for a,_ in P)-22;x1=max(a for a,_ in P)+22;y0=min(b for _,b in P)-22;y1=max(b for _,b in P)+22
    subprocess.run(['./xi','crop','51','0',f'{x0},{y0}',f'{x1},{y1}','--zoom',str(Z),'--maps','height-overlay','--out','scratch/c'],capture_output=True)
    f=f'scratch/c/height-overlay.L0-{x0}-{y0}-{x1}-{y1}-x{Z}.png'
    im=Image.open(f).convert('RGB');d=ImageDraw.Draw(im)
    for p in ps:
        d.line([((x-x0)*Z,(y-y0)*Z) for x,y in p],fill=(255,0,255),width=5)
        x,y=p[0];d.text(((x-x0)*Z+8,(y-y0)*Z),'A',fill=(0,0,0))
    d.text((6,6),f'({k}) x{x0} y{y0}',fill=(0,0,0),font_size=26)
    tiles.append(im)
for n in range(0,13,4):
    b=tiles[n:n+4]; 
    W=max(i.width for i in b);
    s=Image.new('RGB',(sum(i.width for i in b)+10*len(b),max(i.height for i in b)));x=0
    for i in b: s.paste(i,(x,0));x+=i.width+10
    s.save(f'scratch/prop{n//4}.png');print(s.size)
