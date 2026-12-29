import sys;sys.path.insert(0,'scratch')
from base import *
h=np.load('scratch/h.npy');sl=np.load('scratch/slope.npy')
ok=(sl<36)&(np.nan_to_num(h,nan=0)>24)
ok=nd.distance_transform_edt(ok)>0
# fill small bumps (trees, rocks): not-ok blobs under 120 yalm2
lab,n=nd.label(~ok);sz=nd.sum(~ok,lab,range(1,n+1));ok|=np.isin(lab,1+np.where(sz<16*110)[0])
e=nd.distance_transform_edt(ok)>5
lab,n=nd.label(e)
sz=nd.sum(e,lab,range(1,n+1));ob=nd.find_objects(lab)
hh=np.nan_to_num(h)
out=[]
for i in range(n):
    if sz[i]>16*60:
        o=ob[i];m=lab[o]==i+1;v=hh[o][m]
        yy,xx=np.where(m);k=len(yy)//2
        print(i+1,int(sz[i]/16),[o[1].start//4,o[0].start//4,o[1].stop//4,o[0].stop//4],'pt',(xx[k]+o[1].start)//4,(yy[k]+o[0].start)//4,'h',np.percentile(v,[2,50,98]).round(1))
np.save('scratch/ok.npy',ok);np.save('scratch/lab.npy',lab.astype('i4'))
rng=np.random.RandomState(3);pal=(rng.rand(n+1,3)*200+40).astype('u1');pal[0]=0
base=np.asarray(Image.open('scratch/slope.png'));v=(base*.45+pal[lab]*.55*(lab>0)[...,None]).astype('u1')
Image.fromarray(v[1720:6760:3,1980:6920:3]).save('scratch/lab.png')
