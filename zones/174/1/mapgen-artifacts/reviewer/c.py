from PIL import Image
c=Image.open('views/map-992-1168-1048-1216-x16.png').convert('RGB')
for v in range(1196,1216,2): print(v,[(u,c.getpixel((int((u-992)*16),(v-1168)*16+4))) for u in (998.5,999.5,1000.5,1002,1004,1008,1035.5,1036.3)])
