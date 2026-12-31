import subprocess,json,numpy as np
from scipy import ndimage as n
def grid(b):
    o=subprocess.run(['./mgpy','measure.py','grid',*map(str,b),'--step','1','--trim','L0'],capture_output=True,text=True).stdout.splitlines()
    return np.array([[np.nan if x=='-' else float(x) for x in l.split()[1:]] for l in o[2:]])
def rock(name,b,seed):
    g=grid(b); m=np.isnan(g)|(g>4.45)          # about 1 yalm over the 3.5 floor
    l,_=n.label(m,np.ones((3,3))); k=l[seed[1]-b[1],seed[0]-b[0]]
    r=n.binary_fill_holes(l==k); y,x=np.where(r)
    print(name,'box',x.min()+b[0],y.min()+b[1],x.max()+b[0]+1,y.max()+b[1]+1,'px2',r.sum(),'yalm2',round(r.sum()/2.56,1),'max h',np.nanmax(np.where(r,g,np.nan)))
rock('J-5',(1249,682,1259,697),(1254,690))
rock('J-6',(1237,711,1246,726),(1241,719))
rock('G-9 n',(865,1128,875,1145),(870,1137))
rock('G-9 s',(853,1159,863,1174),(858,1167))
rock('pillar1',(966,1137,982,1152),(974,1144))
rock('pillar2',(1002,1152,1018,1168),(1010,1160))
rock('I-6 cone',(1131,769,1141,780),(1136,774))
rock('H-9 cone w',(939,1153,949,1163),(944,1158))
rock('H-9 cone e',(1025,1163,1035,1173),(1030,1168))
