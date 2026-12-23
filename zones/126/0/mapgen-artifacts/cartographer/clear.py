# clear width of each way in the composed picture: the widest disc that still gets through, inside a box
import numpy as np,sys
from PIL import Image
from scipy import ndimage as N
Z=6
im=np.asarray(Image.open('views/map-740-640-1240-1120-x6.png').convert('RGB')).astype(int)
D=N.distance_transform_edt(im.sum(2)>=230)/Z*2
W={'north (NW-NE)':((950,795,1030,840),(960,818),(1024,812)),
'NW-pit':((925,860,1000,930),(930,867),(992,926)),
'NE-pit':((1015,860,1060,935),(1040,868),(1026,928)),
'pit-south':((960,950,995,1025),(989,962),(977,1018)),
'SW-pit':((880,985,985,1025),(894,992),(977,1010)),
'bend-S field':((965,1010,1030,1060),(977,1015),(1022,1050)),
'S arm':((966,1050,1030,1090),(985,1070),(1022,1075)),
'S cave mouth':((1100,1015,1170,1055),(1118,1022),(1160,1041)),
'W cave inlet':((835,650,870,710),(848,660),(850,705)),
'W arm':((740,965,790,1010),(751,995),(784,985))}
for n,(b,p,q) in W.items():
    d=D[(b[1]-640)*Z:(b[3]-640)*Z,(b[0]-740)*Z:(b[2]-740)*Z]
    at=lambda l,c:l[(c[1]-b[1])*Z,(c[0]-b[0])*Z]
    r=0
    for t in np.arange(.2,12,.2):
        l,_=N.label(d>=t)
        # the nearest clear spots of this width beside the two ends
        def near(c):
            y,x=(c[1]-b[1])*Z,(c[0]-b[0])*Z; k=l[max(0,y-24):y+25,max(0,x-24):x+25]; return set(k[k>0])
        if near(p)&near(q): r=t
    dd=np.where(d>=r+.2,1,0); 
    print(n,round(r,1))
