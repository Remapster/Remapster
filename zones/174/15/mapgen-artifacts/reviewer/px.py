from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,x,y in [('passage',769,650),('nw way',800,696),('G-5',860,703),('G/H-6',940,706),('H-6 low',1024,755),('junction',1110,825),('I-8 main',1160,1010),('slope',885,1180),('lowest',835,1285)]:
    print(n,(x,y),im.getpixel((x-64,y-64)))
