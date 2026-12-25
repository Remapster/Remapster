from PIL import Image
import sys
im=Image.open('views/map-704-576-1600-1600-x1.png').convert('RGB')
for n,x,y in [('ring',940,1020),('ring S',1030,1105),('street',1160,890),('hall N',1275,820),('hall N mid',1270,880),('ramp top',1306,850),('ramp mid',1306,880),('ramp low',1303,905),('low N',1261,965),('low room',1262,1015),('low room2',1285,1030),('low S',1261,1080),('ramp S low',1303,1135),('ramp S mid',1306,1170),('hall S',1270,1170),('hall S2',1268,1240),('E way',1338,1020),('NE hall',1350,880),('SE hall',1345,1170),('NE shop',1465,880),('NE shop low',1470,905),('S shop',1365,1290),('S shop low',1333,1285),('shaft top',1050,973),('shaft mid',1080,1020),('shaft low',1062,1065),('hall corner',1305,950),('outside',1200,1000)]:
    print(n,x,y,im.getpixel((x-704,y-576)))
