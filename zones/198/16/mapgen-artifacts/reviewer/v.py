import subprocess
from PIL import Image,ImageDraw
# camera 24 px beside each pillar, same lens, so widths compare
P=[("1141,891",1141,891,0,25,0),("1161,895 drawn",1161,895,-4,24,10),("1406,1032 drawn",1406,1032,-24,0,90),("1166,1070 drawn",1166,1070,-24,0,90),
("1202,1013",1202,1013,24,0,270),("1358,1038",1358,1038,0,-24,180),("1151,1034",1151,1034,-24,0,90),("1147,1093",1147,1093,24,0,270),("1394,1012",1394,1012,0,24,0),("1220,1026",1220,1026,-24,0,90)]
im=Image.new('RGB',(2000,1180));d=ImageDraw.Draw(im)
for i,(n,x,y,dx,dy,yaw) in enumerate(P):
    f=f'views/q{i}.png'
    r=subprocess.run(['./mg','view','198/16','--at',f'{x+dx},{y+dy}','--yaw',str(yaw),'--pitch','8','--fov','80','--size','800x800','--out',f],capture_output=True,text=True)
    if r.returncode: print(n,r.stdout,r.stderr); continue
    a=Image.open(f).convert('RGB').resize((500,500)).crop((0,0,500,560))
    X,Y=(i%4)*500,(i//4)*390
    im.paste(a.resize((390,390)).crop((0,0,390,390)),(X,Y)); d.text((X+4,Y+4),n,fill='yellow')
im.save('views/q.png')
