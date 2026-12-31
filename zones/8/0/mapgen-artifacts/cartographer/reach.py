import sys; sys.path.insert(0,'.')
import numpy as np, measure
from scipy import ndimage as nd
import math,shapely,json
h=measure.heights('gully',440,560,1620,1500)[0]; w=(~np.isnan(h)).astype(float)
S={}
for sg in(1.0,1.5):
    g=nd.gaussian_filter(np.nan_to_num(h)*w,sg)/np.maximum(nd.gaussian_filter(w,sg),1e-3)
    a,b=np.gradient(g); s=np.hypot(a,b)*3.2; s[np.isnan(h)]=99; S[sg]=(s,g)
pts=dict(NW_895_910=(895,905),NW2_870=(862,930),wsh_812=(815,985),w_770=(768,1030),sw_815=(812,1068),e_855=(855,1025),mid_880=(880,970),shelfN_935=(935,942),sh_1000=(995,945),sh_1070=(1072,938),e_1155=(1154,1025),s_1200=(1195,1070),s_1225=(1226,1100),n_1240=(1238,1030),n_1248=(1248,1060),n1320=(1320,1108),n1412=(1412,1105),n1455=(1455,1112),e1495=(1495,1155),e1498=(1497,1285),s1340=(1335,1200),s1390=(1395,1238),s1407=(1407,1280),s1452=(1452,1328),w1283=(1283,1155),a942=(942,1113),a908=(908,1080),b898=(895,1145),b984=(984,1155),b975=(975,1178),c1060=(1065,1243),c1110=(1110,1285),d950=(950,1323),e1025=(1024,1410),f1067=(1067,1455),f1112=(1110,1410),g897=(897,1285),mound=(1422,1195),terr=(1010,850),nn=(1055,683),NE=(1165,675),E1165=(1172,800),E1190=(1190,855),E1240=(1240,865))
for n,(x,y) in pts.items():
    out=[]
    for sg,(s,g) in S.items():
        t=None
        for th in np.arange(.8,4,.1):
            l,_=nd.label(s<th)
            w0=l[y-560-3:y-560+4,x-440-3:x-440+4]
            if (w0==l[760-560,1060-440]).any(): t=round(th,1);break
        out.append(t)
    print(n,(x,y),'h',round(S[1.0][1][y-560,x-440],1),'needs',out)
