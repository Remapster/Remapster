import numpy as np
from PIL import Image,ImageDraw
P=[(1562,1310),(1564,1308),(1562,1304),(1566,1303),(1568,1307),(1573,1306),(1578,1310),(1578,1314),(1573,1318),(1568,1317),(1566,1321),(1562,1320),(1564,1316),(1562,1314)]
S=20;x0,y0,x1,y1=1548,1292,1592,1332
sheet=Image.new('RGB',((x1-x0)*S*2,(y1-y0)*S*2))
for i,(n,ex,ey,yaw) in enumerate([('w',1546,1312,90),('e',1590,1312,270),('n',1572,1290,180),('s',1572,1334,0)]):
    im=np.array(Image.open(f'views/{n}.png').convert('RGB'));H,W=im.shape[:2]
    X,Y=np.meshgrid(np.arange(x0,x1,1/S)+.5/S,np.arange(y0,y1,1/S)+.5/S)
    dx,dy=(X-ex)/1.6,(Y-ey)/1.6;dz=-20.4+12
    a,p=np.radians(yaw),np.radians(-35)
    g=dx*np.sin(a)-dy*np.cos(a);r=dx*np.cos(a)+dy*np.sin(a)
    f=g*np.cos(p)+dz*np.sin(p);u=-g*np.sin(p)+dz*np.cos(p)
    f=np.where(f>.1,f,np.nan)
    px=W/2+W/2*r/f;py=H/2-W/2*u/f
    ok=(px>=0)&(px<W)&(py>=0)&(py<H)
    o=np.zeros(X.shape+(3,),np.uint8);o[ok]=im[py[ok].astype(int),px[ok].astype(int)]
    t=Image.fromarray(o);d=ImageDraw.Draw(t)
    d.line([((x-x0)*S,(y-y0)*S) for x,y in P+P[:1]],fill=(255,0,0),width=2);d.text((5,5),n,fill=(255,0,0))
    sheet.paste(t,((i%2)*t.width,(i//2)*t.height))
sheet.save('views/warp.png')
