import json
from PIL import Image
m=Image.open('preview/map.png').convert('RGB'); print(m.size)
s=m.size[0]/2048
for n,p in dict(deck_w=(1072,953),deck=(1080,953),deck2=(1092,953),deck_e=(1096,953),floor_s=(1080,1012),floor_w=(1052,955),floor_w2=(1030,960),floor_n=(1080,936),floor_mid=(1040,1005),pillar=(1041,946),rock=(1150,900)).items():
    print(n,p,'#%02x%02x%02x'%m.getpixel((int(p[0]*s),int(p[1]*s))))
