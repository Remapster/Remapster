import subprocess,sys
from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
pts=dict(ledgeW=(470,850),terrW=(700,820),hillD9=(590,1090),hillD9b=(520,1050),wayE8=(690,1000),wayD10=(500,1130),hillF12=(740,1465),wayE12=(640,1440),wayE11=(560,1400),ledgeF11=(700,1370),platN=(960,700),platM=(1100,700),platS=(1130,900),platE=(1280,800),platSW=(1000,950),hollow=(990,850),K6=(1420,800),K5basin=(1390,690),K7=(1330,880),K7e=(1400,870),L8=(1510,1000),L9=(1500,1130),M7=(1650,900),J9way=(1100,1130),K9=(1350,1160),K10=(1480,1310),K12=(1360,1540),L12=(1500,1510))
import re
for k,(x,y) in pts.items():
    b=im.crop((x-64-3,y-64-3,x-64+4,y-64+4)); px=list(b.getdata()); c=tuple(sum(p[i] for p in px)//len(px) for i in range(3))
    o=subprocess.run(['./mgpy','measure.py','at',str(x),str(y),'--trim','ravine'],capture_output=True,text=True); print(k,(x,y),c,(o.stdout+o.stderr).strip().replace('\n',' | ')[-90:])
