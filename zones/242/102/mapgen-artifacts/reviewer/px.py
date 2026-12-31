from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
from collections import Counter
for x,y in [(1000,1040),(800,860),(640,1030),(620,1228),(640,1400),(740,1540),(840,1610),(940,1640),(1000,1640),(1110,1640),(1200,1600),(1290,1540),(1010,1720),(1320,1500),(1420,1000),(1430,1150),(1430,1240)]:
    c=Counter(im.getpixel((x-64+i,y-64+j)) for i in range(-8,9) for j in range(-8,9))
    print(x,y,'#%02x%02x%02x'%c.most_common(1)[0][0])
