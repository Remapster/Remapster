from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,x,y in [('west exit',703,900),('west tunnel',776,968),('west cave',890,890),('north arm',1015,825),('mid tunnel',955,1010),('to round',1040,1095),('round',1165,1140),('S way',1092,1240),('E tunnel',1265,1212),('E exit',1340,1170),('wide cave',1325,955),('N nook',1348,875),('to 160/8',1300,1085)]:
    print(n,im.getpixel((x-64,y-64)))
