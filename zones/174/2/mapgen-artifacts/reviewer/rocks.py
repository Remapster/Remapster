import re,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from xml.etree import ElementTree as ET
a=np.array(Image.open("heightmap.L0.webp"));H=-11.852+a[...,0]/255*53.571;H[a[...,3]==0]=np.nan
im=Image.new("L",(2048,2048),0);dr=ImageDraw.Draw(im)
for e in ET.parse("drawing.svg").iter():
    if e.get("id")=="floor-1":
        for k,s in enumerate(x for x in e.get("d").split("M") if x.strip()):
            r=[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',s)]
            dr.polygon(r,fill=255 if k==0 else 0)
F=np.array(im)>0
G=np.where(np.isnan(H),99,H)
# base: opening of the heights by a 25 px disc = ground without small tops
y,x=np.ogrid[-12:13,-12:13];D=x*x+y*y<=144
base=nd.grey_opening(np.where(np.isnan(H),np.nanmin(H),H),footprint=D)
T=(G-base>1.0)&F&~np.isnan(H)
L,n=nd.label(T,np.ones((3,3)))
for i,s in enumerate(nd.find_objects(L),1):
    m=L==i;A=m.sum()
    if A<20: continue
    ring=nd.binary_dilation(m,iterations=4)&~nd.binary_dilation(m,iterations=2)
    top=np.nanmax(H[m]);r=H[ring&F]
    free=(ring&~F).sum()/ring.sum()
    print("at",(s[1].start+s[1].stop)//2,(s[0].start+s[0].stop)//2,"size",s[1].stop-s[1].start,"x",s[0].stop-s[0].start,"area",A,"top %.1f"%top,"ring %.1f..%.1f"%(np.nanmin(r),np.nanmax(r)),"edge share %.2f"%free)
