"""Finds the log bridges in the texture map, and the gully under each from the height map. Writes scratch/logs.json."""
import glob, json, sys, os
import numpy as np
from PIL import Image
from scipy import ndimage as ni
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from steep import load
X0,Y0,Z=770,770,4
im=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
r,g,b=im[...,0],im[...,1],im[...,2]
m=(r>=g*1.02)&(b>g*.62)&(r+g+b>90)&(r+g+b<600)
m=ni.binary_closing(ni.binary_opening(m,iterations=2),iterations=5)
lab,n=ni.label(m); H=ni.median_filter(np.nan_to_num(load(),nan=99),3)
ref=[(880,794),(909,795),(859,819),(935,815),(859,909),(935,912),(880,935),(909,933),(1011,795),(1040,793),(985,815),(1061,819),(1101,859),(1127,879),(985,912),(1125,909),(1011,933),(1104,935),(819,987),(912,985),(793,1007),(933,1010),(795,1037),(935,1040),(815,1063),(909,1061),(1007,985),(1104,985),(987,1010),(1125,1010),(985,1040),(1011,1061),(1165,1051),(1191,1071),(1049,1104),(1189,1101),(1168,1127)]
C={'nw':(890,864),'ne':(1040,880),'sw':(864,1026),'se':(1090,1060)}
out=[]
for i,s in enumerate(ni.find_objects(lab),1):
    y0,y1=s[0].start/Z+Y0,s[0].stop/Z+Y0; x0,x1=s[1].start/Z+X0,s[1].stop/Z+X0
    w,h=x1-x0,y1-y0
    if not(10<max(w,h)<16 and 3<min(w,h)<7): continue
    cx,cy=(x0+x1)/2,(y0+y1)/2; near=min(ref,key=lambda p:abs(p[0]-cx)+abs(p[1]-cy)); dd=abs(near[0]-cx)+abs(near[1]-cy)
    hor=w>h
    top=np.median(H[int(cy*2)-2:int(cy*2)+3,int(cx*2)-2:int(cx*2)+3])
    def run(off):
        # the low run beside the log, along it
        a0,a1=(x0,x1) if hor else (y0,y1)
        t=np.arange(a0,a1,.5); 
        v=[H[int(off*2),int(q*2)] if hor else H[int(q*2),int(off*2)] for q in t]
        low=[q for q,z in zip(t,v) if z<top-2.2]
        return (round(low[0],1),round(low[-1]+.5,1),len(low)) if low else None
    s0,s1=(y0,y1) if hor else (x0,x1)
    out.append(dict(hor=bool(hor),box=[x0,y0,x1,y1],lo=run(s0-1.2),hi=run(s1+1.2),top=round(float(top),1),ref=near,d=round(dd,1)))
    print(out[-1])
print(len(out),'missing',[p for p in ref if p not in [o['ref'] for o in out]])
json.dump(out,open('scratch/logs.json','w'))
