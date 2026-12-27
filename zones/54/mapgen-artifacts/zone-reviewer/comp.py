import json
from PIL import Image,ImageChops
W={int(m['map'].split('/')[1]):m['world_to_px'] for m in json.load(open('round.json'))['maps']}
# world px frame: X=1.6x+ox
def im(m): return Image.open(f'maps/{m}/views/map-64-64-1984-1984-x1.png').convert('RGB')
def comp(ms,box,name,blend=False):
    x0,z1,x1,z0=box # world
    w=int((x1-x0)*1.6);h=int((z1-z0)*1.6);out=[]
    for m in ms:
        bx=W[m]['x'][1];by=W[m]['y'][1]
        px0=1.6*x0+bx;py0=-1.6*z1+by
        c=Image.new('RGB',(w,h),'white');c.paste(im(m),(round(64-px0),round(64-py0)));out.append(c)
    s=Image.new('RGB',(w*len(ms)+10*len(ms),h),'red')
    for i,c in enumerate(out): s.paste(c,(i*(w+10),0))
    s.save(f'scratch/{name}.png')
    if len(ms)==2: ImageChops.multiply(out[0],out[1]).save(f'scratch/{name}_mul.png')
comp([2,3],(-700,-100,-150,-800),'c23')
comp([1,10],(130,420,560,-60),'c110')
comp([10,11],(-330,420,-0,-60),'c1011')
