from PIL import Image
im=Image.open('views/map-690-1235-760-1290-x8.png').convert('RGB')
for x in (714,733):
    print(x,[(y,im.getpixel(((x-690)*8,(y-1235)*8))) for y in range(1236,1284,3)])
