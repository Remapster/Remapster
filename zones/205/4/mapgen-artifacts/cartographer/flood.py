import numpy as np
from PIL import Image
from scipy import ndimage as N
im=np.array(Image.open('heightmap.tunnels.webp').convert('RGBA'))
X0,Y0,X1,Y1=740,767,1475,1400
a=im[Y0:Y1,X0:X1]; h=-14.55+a[...,0]/255*36.; ok=a[...,3]>0
h=np.where(ok,h,99.)
gx=np.zeros_like(h);gy=np.zeros_like(h)
gx[:,1:-1]=(h[:,2:]-h[:,:-2])/2*3.2; gy[1:-1]=(h[2:]-h[:-2])/2*3.2
deg=np.degrees(np.arctan(np.hypot(gx,gy)))
for lim in (40,45,50,55):
    m=ok&(deg<=lim)&(h<5.5)
    m=N.binary_erosion(m,np.ones((3,3)))   # way at least ~1 yalm wide
    lab,n=N.label(m)
    s=lab[960-Y0,830-X0]
    print('limit',lim,'chamber',s,'area',(lab==s).sum()/3.2**2)
    for nm,p in dict(shelfW=(774,900),shelfW2=(774,1025),shelfE=(890,900),shelfE2=(891,1022),shelfN=(830,835),shelfS=(830,1083),midN1=(1090,1091),midN2=(1215,1092),midS1=(1090,1212),midS2=(1215,1210),midW=(1030,1150),midE=(1273,1150),eastN=(1220,838),eastW=(1155,900),eastE=(1276,890),eastS=(1200,953),tunW=(897,1160),tunE=(1280,1020),jungle=(1409,1280)).items():
        l=lab[p[1]-Y0,p[0]-X0]
        w=(lab==l) if l else None
        print('  ',nm,'in' if l==s else l, '' if not l else round(w.sum()/3.2**2))
    if lim in(45,50):
        o=np.zeros(h.shape+(3,),np.uint8)+40
        o[ok]=(110,110,110); o[(lab>0)]=(230,170,60); o[lab==s]=(70,170,90)
        img=Image.fromarray(o).resize((o.shape[1]*2,o.shape[0]*2),0); img.save(f'scratch/flood{lim}.png')
