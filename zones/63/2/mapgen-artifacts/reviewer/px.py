from PIL import Image
im=Image.open('views/map-704-704-1344-1472-x2.png').convert('RGB')
for x,y in [(1150,1080),(1185,1030),(1187,1000),(1186,965),(1192,940),(1206,928),(1030,890),(1100,1235)]:
    print(x,y,im.getpixel(((x-704)*2,(y-704)*2)))
