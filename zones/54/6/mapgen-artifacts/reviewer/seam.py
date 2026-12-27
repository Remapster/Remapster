from PIL import Image
import glob
for f,x,ys,x0,y0 in [('views/map-850-1140-882-1192-x16.png',864,range(1141,1190),850,1140),('views/map-1170-792-1200-850-x16.png',1184,range(795,849),1170,792)]:
    im=Image.open(f).convert('RGB')
    print(f); print([(y,im.getpixel(((x-x0)*16+8,(y-y0)*16+8))) for y in ys])
