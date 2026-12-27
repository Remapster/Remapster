import numpy as np,sys,pickle,json
sys.path.insert(0,'.')
import measure
from scipy import ndimage as nd
from shapely.geometry import Polygon,Point,box,LineString
from PIL import Image,ImageDraw
X0,Y0=460,520;k=4
Z=np.load('scratch/h.npz');sl=Z['sl'];H=Z['H']
exec(open('scratch/walk.py').read())
M=W&(sl<0.75)
R=10
E=nd.distance_transform_edt(M)>R
lab,n=nd.label(E)
seeds=[(960,800),(1230,1410),(1500,1095),(600,700),(740,640),(740,580),(530,830),(1450,1215),(1470,1270),(1200,1290),(720,1180),(1480,1060),(1430,1180)]
ids=set(lab[int((y-Y0)*k),int((x-X0)*k)] for x,y in seeds);print([(s,lab[int((s[1]-Y0)*k),int((s[0]-X0)*k)]) for s in seeds])
E=np.isin(lab,list(ids-{0}))
M=nd.distance_transform_edt(~E)<=R+2
# close ledges, ruins, mound flanks
P=np.pad(M,60);P=nd.distance_transform_edt(~P)<=22;P=nd.distance_transform_edt(P)>22;M=P[60:-60,60:-60]
hl,hn=nd.label(~M)
sz=np.bincount(hl.ravel())
for i,s in enumerate(nd.find_objects(hl),1):
    a=sz[i][path]
    edge=s[0].start==0
    if a<900: M[hl==i]=1
    else: print('hole/out',round(a),X0+s[1].start/k,Y0+s[0].start/k,X0+s[1].stop/k,Y0+s[0].stop/k)
lab,n=nd.label(M);print(np.bincount(lab.ravel())[1:]/16)
small=nd.zoom(M.astype('f4'),.5,order=1)>.5
pol=measure.mask_polygon(small,2,(X0,Y0)).buffer(.6).buffer(-1.2).buffer(.6).simplify(.9)
pickle.dump(pol,open('scratch/pol.pkl','wb'))
im=Image.open('views/texture.downs-460-520-1580-1480-x2.png').convert('RGB');d=ImageDraw.Draw(im)
t=0
for p in getattr(pol,'geoms',[pol]):
    for c in [p.exterior,*p.interiors]:
        print(round(p.area),[round(v) for v in c.bounds],len(c.coords)); d.line([((x-X0)*2,(y-Y0)*2) for x,y in c.coords],fill=(255,40,40),width=3)
im.save('scratch/outline3.png')
