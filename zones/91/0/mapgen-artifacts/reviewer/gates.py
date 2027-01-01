import subprocess,math
from PIL import Image,ImageDraw
# door: x,y, direction along the gate (from the mark's path)
G={'2j0':(1284,686,6,3),'2j1':(1271,707,7,3.5),'2j2':(1160,618,-5,6),'2j3':(1388,687,4.5,7),'2j4':(1087,1742,7.5,3),'2j5':(1085.3,787.7,4,7),'2j6':(1121.4,864,0,8),'2j7':(1301.6,826.2,8,-3.5),'2j8':(1488,1120,8,0)}
ims=[]
for k,(x,y,dx,dy) in G.items():
    l=math.hypot(dx,dy); nx,ny=-dy/l,dx/l
    row=[]
    for s in(1,-1):
        cx,cy=x+s*nx*9,y+s*ny*9
        yaw=(math.degrees(math.atan2(-s*nx,s*ny)))%360
        o=f'views/g_{k}_{s}.png'
        r=subprocess.run(['./mg','view','91','0','--at',f'{cx:.1f},{cy:.1f}','--yaw',f'{yaw:.0f}','--pitch','0','--size','480x360','--out',o],capture_output=True,text=True)
        try: im=Image.open(o).convert('RGB')
        except Exception as e: print(k,r.stdout[-300:],r.stderr[-300:]); im=Image.new('RGB',(480,360))
        ImageDraw.Draw(im).text((5,5),f'{k} {s} yaw{yaw:.0f}',fill=(255,0,0)); row.append(im)
    ims.append(row)
W=Image.new('RGB',(480*6,360*3))
for i,r in enumerate(ims):
    for j,im in enumerate(r): W.paste(im,(480*((i%3)*2+j),360*(i//3)))
W.save('views/gates3d.png')
