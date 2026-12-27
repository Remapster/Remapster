from PIL import Image
im=Image.open('views/map-832-704-1216-1344-x2.png').convert('RGB')
for n,x,y in [('hall NE',1150,770),('corridor W',896,960),('small room',858,985),('E corridor',1024,1180),('E leg',1024,1218),('E leg low',1024,1240),('middle',967,1280),('W bend',912,1282),('W leg',896,1240),('W leg top',896,1218),('past cut',896,1210)]:
    X,Y=(x-832)*2,(y-704)*2
    from collections import Counter
    c=Counter(im.getpixel((X+i,Y+j)) for i in range(-6,7) for j in range(-6,7))
    print(n,c.most_common(2))
