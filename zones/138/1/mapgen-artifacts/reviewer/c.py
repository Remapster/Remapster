from PIL import Image
a=Image.open('scratch/z4/map-660-940-780-1040-x8.png').convert('RGB')
print([(x,a.getpixel(((x-660)*8+4,(992-940)*8))) for x in range(672,760,4)])
b=Image.open('scratch/z3/map-1200-960-1740-1140-x2.png').convert('RGB')
print([(x,b.getpixel(((x-1200)*2,(1056-960)*2))) for x in range(1240,1390,6)])
