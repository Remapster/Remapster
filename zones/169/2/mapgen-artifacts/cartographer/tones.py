from PIL import Image
im=Image.open('preview/map.png').convert('RGB'); k=im.width/2048
import sys
for n,p in {'west tunnel':(640,1120),'west basin':(480,1112),'east basin of W hall':(928,1238),'way 576':(585,1056),'north tunnel':(864,830),'south tunnel':(1150,1248),'canal bed N':(975,864),'W hall channel':(812,1248),'W hall corner':(815,1190),'walkway -16':(1090,864),'round room -16':(992,934),'entrance 0':(992,770),'loft way -10':(1056,965),'middle hall 8':(950,1100),'ramp top':(1010,1056),'ramp mid':(1056,1095),'ramp low way':(928,1160),'way 984 seam W':(978,1184),'way 984 seam E':(988,1184),'NW hall walk -20':(931,1015),'NW sunken -23.5':(920,1016),'SE hall walk':(1046,1125),'SE sunken':(1003,1152)}.items():
    print(f'{n:24}',im.getpixel((round(p[0]*k),round(p[1]*k))))
