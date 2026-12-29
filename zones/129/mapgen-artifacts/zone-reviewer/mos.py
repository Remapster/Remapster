import json
from PIL import Image
R=json.load(open('round.json'))['maps'];P=json.load(open('passages.json'))['passages']
off={int(m['map'].split('/')[1]):(m['world_to_px']['x'][1],m['world_to_px']['y'][1]) for m in R}
im={i:Image.open(f'maps/{i}/views/map-64-64-1984-1984-x1.png').convert('RGB') for i in off}
# darkest-pixel mosaic in zone coords, map 8 as origin
from PIL import ImageChops
b=json.load(open('scratch/boxes.json'))
S=(1450,1450);M=Image.new('RGB',S,(255,255,255))
for i,(x,y) in off.items():
    bx=[int(v) for v in b[str(i)]];p=45
    c=im[i].crop((bx[0]-p-64,bx[1]-p-64,bx[2]+p-64,bx[3]+p-64))
    X=int(bx[0]-p-x+760);Y=int(bx[1]-p-y+680)
    t=Image.new('RGB',S,(255,255,255));t.paste(c,(X,Y));M=ImageChops.darker(M,t)
M.save('scratch/mosaic.png')
# passage pairs, 100px around, x3
n=len(P);cw=2*300+20;W=7;H=-(-n//W)
from PIL import ImageDraw
for part in range(2):
    ps=P[part*24:(part+1)*24]
    o=Image.new('RGB',(4*cw,6*325),(255,255,255));d=ImageDraw.Draw(o)
    for k,q in enumerate(ps):
        x0=(k%4)*cw;y0=(k//4)*325
        d.text((x0,y0),f"{q['maps']} {q['box']}",fill=(0,0,0))
        for j,m in enumerate(q['maps']):
            px=q['px'][str(m)];c=im[m].crop((px[0]-114,px[1]-114,px[0]-14,px[1]-14)).resize((300,300),3);o.paste(c,(x0+j*303,y0+14))
    o.save(f'scratch/pass{part}.png')
print(n)
