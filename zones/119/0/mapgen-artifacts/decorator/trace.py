import json,math
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
im=np.asarray(Image.open('views/texture.spine-480-560-1440-1420-x4.png').convert('RGB')).astype(int)
Z=4;OX,OY=480,560
A="160,55 160,90 162,130 163,175 190,190 212,200 224,225 230,245 260,256 290,258 320,255 340,265 350,285 353,330 355,370 380,382 403,388 420,380 470,388 500,380 530,384 542,370 550,340 570,322 598,308 612,270 625,256 660,258 690,252 722,254 740,258 800,256 850,259 895,257 915,268 927,290 928,360 928,460 925,490 931,525 920,565 890,578 867,592 862,630 864,700"
B="864,700 862,735 850,758 830,768 780,767 740,768 700,768 680,778 672,800 669,825 672,850 668,880 640,893 600,893 540,896 480,896 440,898 420,915 412,940 395,955 360,960 310,960 292,975 285,1000 270,1020 230,1023 150,1024 115,1027 98,1045 97,1080 95,1200 98,1255 112,1275 145,1283 158,1305 165,1330 190,1345 215,1355 225,1390 245,1407 275,1411 310,1405 340,1405 357,1411 395,1408 412,1425 425,1460 460,1474 478,1495 480,1560 477,1600 480,1670"
C="864,700 880,704 930,700 970,707 988,725 993,750 1015,768 1065,763 1105,773 1118,795 1125,825 1160,833 1200,838 1230,828 1260,836 1300,830 1312,800 1320,770 1350,770 1385,765 1427,771 1445,765 1500,768 1545,769 1565,785 1573,815 1595,830 1640,832"
def isroad(x,y):
  ix,iy=int((x-OX)*Z),int((y-OY)*Z)
  r,g,b=im[iy,ix]; return b>98 and r-b<50 and r>135 and r<185
out={}
for n,s in zip('ABC',(A,B,C)):
  P=[(OX+a/2,OY+b/2) for a,b in (map(float,t.split(',')) for t in s.split())]
  Q=[];W=[]
  for i,p in enumerate(P):
    a=P[max(0,i-1)];b=P[min(len(P)-1,i+1)];d=math.hypot(b[0]-a[0],b[1]-a[1]);nx,ny=-(b[1]-a[1])/d,(b[0]-a[0])/d
    hits=[t/4 for t in range(-28,29) if sum(isroad(p[0]+nx*t/4+dx*.5,p[1]+ny*t/4+dy*.5) for dx in(-1,0,1) for dy in(-1,0,1))>=5]
    if len(hits)>=5 and i not in(0,len(P)-1): c=(hits[0]+hits[-1])/2;w=hits[-1]-hits[0]
    else: c=0;w=None
    Q.append((round(p[0]+nx*c,1),round(p[1]+ny*c,1)));W.append(w)
  print(n,list(zip(Q,W)));out[n]=(Q,W)
json.dump(out,open('scratch/road.json','w'))
print('spine')
for x in range(592,1432,8 ):
  col=im[:, (x-OX)*Z+1]; ys=[OY+i/Z for i,(r,g,b) in enumerate(col) if r>170 and b>140 and r-b<60 and r<246 and 925<OY+i/Z<1022]
  if ys: print(x,min(ys),max(ys),end=' | ')
