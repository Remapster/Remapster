import numpy as np
from scipy import ndimage as nd
from PIL import Image
f=np.load('scratch/h.npy')
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def comp(t):
    ids=np.arange(f.size).reshape(f.shape); a=[];b=[]
    ok=f>-0.6
    for s,d in (((slice(None),slice(None,-1)),(slice(None),slice(1,None))),((slice(None,-1),slice(None)),(slice(1,None),slice(None)))):
        m=(abs(f[s]-f[d])<=t)&ok[s]&ok[d]; a.append(ids[s][m]); b.append(ids[d][m])
    a=np.concatenate(a); b=np.concatenate(b)
    return connected_components(coo_matrix((np.ones(len(a)),(a,b)),(f.size,f.size)))[1].reshape(f.shape)
pts=dict(NEstrip=(1000,480),arcN=(1000,600),islet3=(980,740),NWislet=(720,600),west=(680,800),wterr=(675,955),wn=(675,945),strip2=(945,660),nship=(950,745),midship=(1030,1230),sship=(1060,1295),knob10=(1026,1195),plank=(1040,1206),low=(1070,1195),spur=(1083,1200),plat=(1130,1180),south=(1050,1385),trees=(1280,640),SW=(790,1430),mid=(870,1340),bridgeW=(805,1322),roomE=(1205,990),roomEw=(1172,990),room2=(1190,1080),room2w=(1180,1045),isl=(1115,860),e=(1150,800),nn=(1050,680),nb=(1050,760),c=(1000,990),k1=(1095,1312),knobS=(1036,1345),pil=(900,1040),swr=(985,1170),n2=(890,690),mound=(970,792),capz=(1260,920),bow=(970,765),west2=(840,910),islsw=(860,1120),ex=(1290,860))
for t in (.38,.5,.7,1.0):
    c=comp(t); g={}
    for n,(x,y) in pts.items(): g.setdefault(c[(y-380)*2,(x-600)*2],[]).append(n)
    print(t,sorted(g.values(),key=len,reverse=True))
for x in (1035,1048,1060,1070): print(x,[round(f[(y-380)*2,(x-600)*2],1) for y in range(722,756,2)])
for x in (902,905,908,911,914,917): print(x,[round(f[(y-380)*2,(x-600)*2],1) for y in range(580,646,3)])
