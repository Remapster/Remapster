from PIL import Image
a=Image.open('views/map-450-690-860-1290-x2.png').convert('RGB')
b=Image.open('views/map-780-1040-1100-1410-x2.png').convert('RGB')
for n,x,y in (('north tunnel',864,780),('way 832,800',845,800),('west tunnel',620,1120),('way 576,1056',590,1056),('west round room',470,1108),('walkway passage',745,1056)):
    if x<860: print(n,a.getpixel((int((x-450)*2),int((y-690)*2))))
for n,x,y in (('round room 928,1248',912,1248),('south round room',1042,1376),('west hall channel',800,1248),('south tunnel',1056,1290),('walkway',880,1315)):
    print(n,b.getpixel((int((x-780)*2),int((y-1040)*2))))
