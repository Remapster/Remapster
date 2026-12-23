from PIL import Image
im=Image.open('views/map-1088-956-1168-1090-x8.png').convert('RGB')
for n,x,y in [('stair top',1128,972),('stair mid',1112,972),('stair nw',1100,972),('west flight',1101,995),('landing',1103,1024),('foot',1125,1024),('hall',1138,1040),('hall N',1138,990),('room',1164,975),('paper',1151,970)]:
    print(n,im.getpixel(((x-1088)*8,(y-956)*8)))
