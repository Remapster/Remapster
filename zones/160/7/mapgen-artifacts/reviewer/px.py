from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,x,y in [('west tunnel',776,960),('west cave',900,895),('north arm',1020,832),('mid tunnel',958,1010),('to round',1040,1095),('round',1170,1140),('S way',1089,1240),('E tunnel',1270,1216),('E exit',1343,1170),('N link',1090,1010),('wide cave',1330,960),('N nook',1345,875),('to 160/8',1340,1050)]:
    print(n,im.getpixel((x-64,y-64)))
