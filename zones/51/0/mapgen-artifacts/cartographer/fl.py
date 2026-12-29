import numpy as np, colorsys
from PIL import Image, ImageDraw
from scipy import ndimage as nd
X0,Y0=320,480
z=np.load('scratch/base.npz'); h,ok,rng=z['h'],z['ok'],z['rng']
print(np.percentile(rng[ok],[50,75,90,95,98,99]))
block=(rng>1.0)|~ok
seeds=[(1360,900),(1080,850),(784,620),(850,745),(1260,1110),(440,980),(640,1080),(560,1400),(1040,1370),(660,1000),(520,1240),(1350,1180),(880,1430)]
d=nd.distance_transform_edt(~block)
for r in (0.5,2,4,6,8,10):
    f=d>r; lab,n=nd.label(f); s=np.bincount(lab.ravel()); s[0]=0
    ids=[lab[(y-Y0)*4,(x-X0)*4] for x,y in seeds]
    print(r,'comps',(s>4000).sum(),'share of largest',round(s.max()/s.sum(),2),ids,[int(s[i]//16) for i in ids])
    c=np.zeros((n+1,3),np.uint8); rs=np.random.RandomState(2)
    for i in np.where(s>1500)[0]:
        c[i]=[int(255*v) for v in colorsys.hsv_to_rgb(rs.rand(),.6,.6+.4*rs.rand())]
    im=c[lab]; im[block&ok]=(255,255,255); im[~ok]=(40,40,60)
    Image.fromarray(im[::2,::2]).save(f'scratch/fl{r}.png')
