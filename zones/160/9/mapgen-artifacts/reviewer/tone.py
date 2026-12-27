from PIL import Image
im=Image.open('views/map-448-576-1472-1344-x2.png').convert('RGB')
for n,x,y in [('crossing',1024,1120),('ramp foot',1100,1119),('mid',1157,1050),('mid2',1215,992),('upper',1270,958),('top',1280,932),('chamber',1155,730),('west',740,985)]:
    print(n,x,y,im.getpixel(((x-448)*2,(y-576)*2)))
