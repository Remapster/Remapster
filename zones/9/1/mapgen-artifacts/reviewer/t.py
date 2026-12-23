import re,glob
from PIL import Image
im=Image.open('views/map-1330-860-1460-930-x8.png').convert('RGB')
print([(1330+x/8,im.getpixel((x,(888-860)*8))) for x in range(0,900,40)])
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,p in dict(N1=(992,864),N2=(1056,925),W=(864,992),E=(1184,1000),S=(992,1120),passE=(1115,930),p1=(1250,890),p2=(1290,890),p3=(1350,890),ledgeNW=(975,990),ledgeSE=(1070,1050),ring=(1024,1008),bridge=(1024,990),shaft=(1060,1020),lift=(1024,1024)).items(): print(n,im.getpixel((p[0]-64,p[1]-64)))
