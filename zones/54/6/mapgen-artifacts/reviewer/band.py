from PIL import Image
im=Image.open('views/map-850-1140-882-1192-x16.png').convert('RGB')
for x in range(857,874):
    print(x,[im.getpixel(((x-850)*16+8,(y-1140)*16+8)) for y in (1149,1150,1151,1152,1153,1154)])
print([ (y/16+1140,im.getpixel((14*16+8,y))) for y in range(160,225,4)])
