exec(open('scratch/basin.py').read().split('T=[')[0])
def get(m,p):
    if (m,p) not in c: c[m,p]=Image.open(sorted(glob.glob(f'maps/{m}/views/{p}*x3.png'))[0]).convert('RGB')
    return c[m,p]
R=95;W=570
for name,(A,B) in {'s67':((6,1140,1020),(7,748,1148)),'s810':((8,896,1120),(10,1088,928))}.items():
    out=Image.new('RGB',(W*4+30,(W+26)*2),'white');d=ImageDraw.Draw(out)
    for i,(m,x,y) in enumerate((A,B)):
        for j,p in enumerate(('map','texture','walkable','gamemap')):
            get(m,p); out.paste(crop(m,p,x,y,R),(j*(W+10),i*(W+26)+24))
        d.text((4,i*(W+26)+2),f'map {m} at {x},{y}',fill='black',font_size=18)
    out.save(f'scratch/{name}.png')
