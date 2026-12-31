import re,sys
import numpy as np
from PIL import Image,ImageDraw
im=Image.open('heightmap.L0.webp').convert('RGBA');a=np.array(im).astype(float)
print(a.shape)
val=a[...,0]
H=-20.992+val/255*(34.163+20.992)
H[a[...,3]<128]=np.nan
new={k:v for k,v in {
'I9w':[[(1104,1124),(1106,1120),(1107,1116),(1106,1112),(1104,1106)]],
'I9e':[[(1134,1114),(1133,1120),(1132,1126),(1135,1132)]],
'J10':[[(1296,1251),(1298,1247),(1299,1243),(1297,1236)]],
'J9':[[(1343,1165),(1338,1167),(1334,1172)],[(1325,1183),(1324,1188),(1325,1193),(1327,1197)]],
'F8w':[[(723,1058),(718,1063)],[(707,1074),(700,1074),(694,1072)]],
'F8e':[[(768,1037),(764,1036),(759,1040)],[(750,1054),(749,1062),(752,1069)]],
'H8':[[(1077,1038),(1085,1036),(1089,1038)],[(1099,1047),(1106,1052)]]}.items()}
box={'I9w':(1088,1098,1116,1140),'I9e':(1120,1098,1150,1140),'J10':(1280,1226,1308,1266),'J9':(1316,1158,1350,1204),'F8w':(686,1048,730,1084),'F8e':(740,1030,776,1078),'H8':(1066,1028,1116,1066)}
svg=open('out/drawing.svg').read()
paths=[(m[1],m[2]) for m in re.finditer(r'<path id="((?:ledge|wall)[^"]*)"[^>]*? d="([^"]+)"',svg)]
Z=16
for k,(x0,y0,x1,y1) in box.items():
    h=H[y0*2:y1*2,x0*2:x1*2]
    st=np.zeros_like(h)
    p=np.pad(h,1,mode='edge')
    w=np.stack([p[1+dy:p.shape[0]-1+dy,1+dx:p.shape[1]-1+dx] for dy in(-1,0,1) for dx in(-1,0,1)])
    st=np.nanmax(w,0)-np.nanmin(w,0)
    lo,hi=np.nanpercentile(h,3),np.nanpercentile(h,80)
    g=np.nan_to_num(np.clip((h-lo)/(hi-lo+.01),0,1))*200+30
    img=np.stack([g,g,g],-1)
    img[...,0]=np.where(st>.9,255,img[...,0])
    img=Image.fromarray(img.astype('uint8')).resize(((x1-x0)*Z,(y1-y0)*Z),0)
    d=ImageDraw.Draw(img); c=lambda q:((q[0]-x0)*Z,(q[1]-y0)*Z)
    for i,s in paths:
        for sub in re.split('M',s)[1:]:
            n=[float(v) for v in re.findall(r'-?[\d.]+',sub)]
            q=list(zip(n[::2],n[1::2]))
            if any(x0-30<a<x1+30 and y0-30<b<y1+30 for a,b in q): d.line([c(t) for t in q],fill=(0,220,0),width=4)
    for l in new[k]: d.line([c(t) for t in l],fill=(60,120,255),width=4)
    for x in range(x0,x1,4): d.text(((x-x0)*Z,0),str(x),fill=(255,255,0))
    for y in range(y0,y1,4): d.text((0,(y-y0)*Z),str(y),fill=(255,255,0))
    img.save(f'scratch/b_{k}.png')
    print(k); 
    for l in new[k]:
        for q in l: 
            X,Y=int(q[0]*2),int(q[1]*2); sub=H[Y-5:Y+6,X-5:X+6]; print(q,round(np.nanmin(sub),1),round(np.nanmax(sub),1),end='; ')
    print()
ims=[Image.open(f'scratch/b_{k}.png') for k in box]
W=sum(i.width+10 for i in ims[:4]);W=max(W,sum(i.width+10 for i in ims[4:]))
S=Image.new('RGB',(W,max(i.height for i in ims[:4])+10+max(i.height for i in ims[4:])));x=0
for i in ims[:4]: S.paste(i,(x,0));x+=i.width+10
y=max(i.height for i in ims[:4])+10;x=0
for i in ims[4:]: S.paste(i,(x,y));x+=i.width+10
S.save('scratch/b_all.png');print(S.size)
