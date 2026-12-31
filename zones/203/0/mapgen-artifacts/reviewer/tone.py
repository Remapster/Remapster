from PIL import Image
im=Image.open('views/map-1088-704-1344-960-x4.png').convert('RGB')
for y in (740,760,775,785,795,810):
    print(y,[(x,im.getpixel(((x-1088)*4+1,(y-704)*4+1))) for x in range(1186,1240,4)])
