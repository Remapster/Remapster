from PIL import Image
im=Image.open('views/map-992-992-1088-1088-x8.png').convert('RGB')
for n,x,y in [('NW bank',1003,1005),('NW shelf',1020,1022),('cavern',1032,1005),('cavern S',1035,1080),('landing8',1022,1038),('landing5',1036,1064),('deckN',1004,1028),('platform',1002,1055),('bridge',1053,1050),('eastbank',1080,1036),('cavern E',1064,1050),('landing16',1020,1070)]:
    print(n,(x,y),im.getpixel((int((x-992)*8),int((y-992)*8))))
