from PIL import Image,ImageDraw
import numpy as np
a=np.asarray(Image.open('heightmap.caves.webp')).astype(float)
ok=a[...,3]>0; h=np.where(ok,-14.26+a[...,0]/255*51.5,np.nan)
d=2  # +-1 px of the map = 1.25 yalm run
g=np.zeros_like(h)
gx=(np.roll(h,-d,1)-np.roll(h,d,1))/1.25; gy=(np.roll(h,-d,0)-np.roll(h,d,0))/1.25
s=np.hypot(gx,gy)
B=[(870,812,914,850,'NW ch'),(876,866,916,906,'W cross'),(1002,818,1050,860,'N ch'),(1006,882,1048,926,'mid cross'),(1132,806,1178,850,'NE ch'),(1132,868,1172,908,'E cross'),(878,1130,920,1178,'SW ch'),(1130,1202,1172,1242,'SE ch'),(1262,1128,1306,1170,'E ch')]
Z=12; o=Image.new('RGB',(3*600,3*600),'white')
for i,(x0,y0,x1,y1,n) in enumerate(B):
    hh=h[y0*2:y1*2,x0*2:x1*2]; ss=s[y0*2:y1*2,x0*2:x1*2]
    r=np.zeros(hh.shape+(3,))
    lo,hi=np.nanpercentile(hh,3),np.nanpercentile(hh,90); v=np.clip((hh-lo)/(hi-lo),0,1)
    r[...,0]=r[...,1]=r[...,2]=90+150*np.nan_to_num(v)
    r[ss>.7]=(255,190,60); r[ss>1.2]=(220,30,30); r[np.isnan(hh)]=(60,80,160)
    m=Image.fromarray(r.astype('uint8')).resize(((x1-x0)*Z,(y1-y0)*Z),0); q=ImageDraw.Draw(m)
    for x in range(x0-x0%5+5,x1,5):
        q.line([((x-x0)*Z,0),((x-x0)*Z,m.height)],fill=(0,0,0) if x%10==0 else (120,120,120))
        if x%10==0:q.text(((x-x0)*Z+2,1),str(x),fill='yellow')
    for y in range(y0-y0%5+5,y1,5):
        q.line([(0,(y-y0)*Z),(m.width,(y-y0)*Z)],fill=(0,0,0) if y%10==0 else (120,120,120))
        if y%10==0:q.text((1,(y-y0)*Z+1),str(y),fill='yellow')
    q.text((60,14),f'{n} {lo:.1f}..{hi:.1f}',fill='cyan'); o.paste(m,(i%3*600,i//3*600))
o.save('views/steep.png')
