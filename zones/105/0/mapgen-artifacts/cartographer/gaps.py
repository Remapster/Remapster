from PIL import Image
import numpy as np
a=np.asarray(Image.open('heightmap.L0.webp')).astype(float)
H=np.where(a[...,3]>0,-26.912+a[...,0]/255*(73.973+26.912),np.nan)
def prof(p,q):
    n=int(max(abs(q[0]-p[0]),abs(q[1]-p[1]))*4)+1
    xs=np.linspace(p[0],q[0],n)*4;ys=np.linspace(p[1],q[1],n)*4
    h=H[ys.round().astype(int),xs.round().astype(int)]
    i=np.arange(n);ok=~np.isnan(h)
    if ok.sum()<5: return ('no data',)
    h=np.interp(i,i[ok],h[ok])
    d=np.hypot(q[0]-p[0],q[1]-p[1])/(n-1)*1.25
    k=4 # rise over ~1.25 yalm
    g=np.abs(h[k:]-h[:-k]);j=g.argmax()
    t=(j+k/2)/(n-1)
    return round(h[0]-h[-1],1), round(g.max(),1), (round(p[0]+t*(q[0]-p[0]),1),round(p[1]+t*(q[1]-p[1]),1))
def ns(name,xr,y0,y1,st=2):
    print(name)
    for x in range(xr[0],xr[1]+1,st): print('  x',x,*prof((x,y0),(x,y1)))
def ew(name,yr,x0,x1,st=2):
    print(name)
    for y in range(yr[0],yr[1]+1,st): print('  y',y,*prof((x0,y),(x1,y)))
print('fall, steepest rise in 1.25 yalm, where')
ew('TESTED gap 718-730',(716,732),772,796)
ew('TESTED gap 654-666',(652,668),804,828)
ew('gap 718-733',(716,736),836,860)
ew('gap 846-858',(842,860),836,858)
ew('south run-out',(746,776),836,862)
ew('north run-out',(800,830),836,862)
ew('t2d929 north',(626,640),872,894)
ns('gap 707-722',(703,726),612,636)
ns('tb6dff west',(664,694),612,640)
ew('tffff2 north',(570,606),742,768)
ns('gap 771-786',(767,790),900,924)
ns('t79e9c west',(726,760),898,930)
