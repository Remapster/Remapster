from PIL import Image
import sys
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,p in {'hall mid':(1010,890),'foot of ledge':(1008,954),'foot -10':(1008,945),'foot east':(1045,975),'foot east2':(1052,970),'terrace':(1012,1030),'terrace n':(1030,1000),'climb':(1130,1080),'chamber':(1150,890),'s tunnel':(1022,1200),'s2':(1022,1270),'s3':(1040,1330),'s end':(1075,1345),'past':(1095,1345),'past2':(1108,1345),'paper':(1300,1300)}.items():
    print(n,p,im.getpixel((p[0]-64,p[1]-64)))
