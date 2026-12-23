from PIL import Image
a=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
print('corridor',[(y,a.getpixel((1081-64,y-64))) for y in range(1340,1416,6)])
print('west',[(x,a.getpixel((x-64,995-64))) for x in range(804,850,4)])
print('hole/floor',a.getpixel((928-64,1056-64)),a.getpixel((915-64,1040-64)),'paper',a.getpixel((880-64,1040-64)))
