from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,x,y in [('mid -10',735,1125),('mid2',700,1165),('S tunnel',672,1240),('N tunnel -20',670,1000),('NE ramp top',800,1090),('ramp',770,1015),('N chamber',925,760),('E junction',1440,930),('E chamber',1310,1080),('S hall',900,1280),('W',570,1150),('deck',460,1270),('platform',375,1290),('low SE',470,1318),('deck tunnel',570,1285),('E passage',1590,900)]:
    print(n,(x,y),im.getpixel((x-64,y-64)))
