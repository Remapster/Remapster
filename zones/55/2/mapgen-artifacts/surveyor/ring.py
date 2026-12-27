import subprocess,math,sys
from PIL import Image,ImageDraw
P=[l.split() for l in open('scratch/pts.txt') if l.strip()]
rows=[]
for n,u,v,r,h in P:
    u,v,r,h=float(u)*4,float(v)*4,float(r),float(h)
    row=[]
    for yaw in (0,90,180,270):
        a=math.radians(yaw);x=u-r*math.sin(a);y=v+r*math.cos(a)
        o=f'views/r_{n}_{yaw}.png'
        subprocess.run(['./mg','view','55/2','--at',f'{x:.0f},{y:.0f}','--yaw',str(yaw),'--pitch','-12','--height',str(h),'--filter','dark','--size','480x360','--out',o],capture_output=True)
        im=Image.open(o).convert('RGB');ImageDraw.Draw(im).text((5,5),f'{n} yaw{yaw}',fill='red');row.append(im)
    rows.append(row)
for k in range(0,len(rows),4):
    W=Image.new('RGB',(1920,360*len(rows[k:k+4])))
    for j,row in enumerate(rows[k:k+4]):
        for i,im in enumerate(row): W.paste(im,(i*480,j*360))
    W.save(f'views/ringb.png')
