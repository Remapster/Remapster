exec(open('scratch/pass.py').read().split('seen=[]')[0])
import os
# basins: map, cx, cy
T=[(3,880,1024),(3,1150,960),(4,1090,1024),(5,1024,1024),(6,900,960),(6,1010,1024),(7,824,1210),(7,1144,1152),(8,896,1010),(9,840,1100),(9,1216,930),(10,1096,1000),(10,940,1213)]
R=75;W=450
def k(m,p): return [os.path.basename(x).split('-')[0] for x in sorted(glob.glob(f'maps/{m}/views/{p}*x3.png'))][0]
for n in range(0,len(T),5):
    t=T[n:n+5];out=Image.new('RGB',(W*4+30,(W+26)*len(t)),'white');d=ImageDraw.Draw(out)
    for i,(m,x,y) in enumerate(t):
        for j,p in enumerate(('map','texture','height','gamemap')):
            f=[q for q in sorted(glob.glob(f'maps/{m}/views/{p}*x3.png'))][0]
            c[m,p]=c.get((m,p)) or Image.open(f).convert('RGB')
            out.paste(crop(m,p,x,y,R),(j*(W+10),i*(W+26)+24))
        d.text((4,i*(W+26)+2),f'map {m} at {x},{y}',fill='black',font_size=18)
    out.save(f'scratch/basin{n//5}.png')
