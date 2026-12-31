import glob,math
from PIL import Image,ImageDraw
import numpy as np
from collections import deque
f=[x for x in glob.glob('views/texture*560-680-1490-1330-x4*.png') if 'overlay' not in x][0]
im=Image.open(f).convert('RGB');a=np.array(im.convert('L')).astype(int);Z=4;X0,Y0=560,680
P=[(799,1058),(928,798),(799,980),(1400,991),(929,737),(978,800),(643,1128),(1056,1053),(1312,861),(744,895),(1196,812),(1308,1059),(1385,1035),(1098,1053)]
sheet=Image.new('RGB',(7*260,2*260));
for n,(x,y) in enumerate(P):
    cx,cy=(x-X0)*Z,(y-Y0)*Z;R=56
    sub=a[cy-R:cy+R,cx-R:cx+R]<195
    # flood fill from centre
    seen=np.zeros_like(sub);q=deque()
    for i in range(R-6,R+6):
        for j in range(R-6,R+6):
            if sub[i,j] and not seen[i,j]:seen[i,j]=1;q.append((i,j))
    while q:
        i,j=q.popleft()
        for k,l in((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
            if 0<=k<2*R and 0<=l<2*R and sub[k,l] and not seen[k,l]:seen[k,l]=1;q.append((k,l))
    ys,xs=np.nonzero(seen);gx,gy=xs.mean(),ys.mean()
    pts=[]
    for t in range(8):
        th=math.pi/4*t+.2;d=(xs-gx)*math.cos(th)+(ys-gy)*math.sin(th);o=abs(-(xs-gx)*math.sin(th)+(ys-gy)*math.cos(th))
        r=d[o<2].max()+1
        pts.append((round((cx-R+gx+r*math.cos(th))/Z+X0),round((cy-R+gy+r*math.sin(th))/Z+Y0)))
    w=(xs.max()-xs.min())/Z;h=(ys.max()-ys.min())/Z
    print((x,y),'size %.0fx%.0f'%(w,h),'touch edge' if (seen[0].any() or seen[-1].any() or seen[:,0].any() or seen[:,-1].any()) else '', 'M'+' L'.join('%d,%d'%p for p in pts)+' Z')
    c=im.crop((cx-R,cy-R,cx+R,cy+R)).resize((252,252));d=ImageDraw.Draw(c);s=252/(2*R)
    q=[(((u-X0)*Z-cx+R)*s,((v-Y0)*Z-cy+R)*s) for u,v in pts];d.line(q+q[:1],fill=(230,0,0),width=2)
    sheet.paste(c,((n%7)*260,(n//7)*260))
sheet.save('views/rocks-check.png')
