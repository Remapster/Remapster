import subprocess,math
from PIL import Image,ImageDraw
G={'c0':(1403.2,1172,135),'c1':(1345.4,1115.8,45),'c2':(1350.4,1055,135),'c3':(1088,1096,90),'c4':(1212.8,880,90),'c5':(1086.3,780,90),'c6':(684.1,762.3,0),'c7':(798.1,622.7,90),'c8':(720.7,597.9,135),'c9':(768,1086.4,0),'ca':(1434.1,1077.8,117)}
R=12
ims=[]
for g,(x,y,yaw) in G.items():
    row=[]
    for s in (0,180):
        w=(yaw+s)%360; a=math.radians(w)
        cx,cy=x-R*math.sin(a),y+R*math.cos(a)
        o=f'scratch/v_{g}_{w}.png'
        r=subprocess.run(['./mg','view','84','0','--at',f'{cx:.1f},{cy:.1f}','--yaw',str(w),'--fov','60','--size','640x480','--out',o],capture_output=True,text=True)
        if r.returncode: print(g,w,r.stderr[-300:],r.stdout[-300:]);continue
        im=Image.open(o).convert('RGB');ImageDraw.Draw(im).text((8,8),f'{g} from {cx:.0f},{cy:.0f} yaw {w}',fill='red');row.append(im)
    ims.append(row)
for k in range(0,len(ims),3):
    b=ims[k:k+3];S=Image.new('RGB',(1280,480*len(b)))
    for j,r in enumerate(b):
        for i,im in enumerate(r):S.paste(im.crop((0,0,640,480)),(640*i,480*j))
    S.save(f'scratch/gates_{k//3}.png')
