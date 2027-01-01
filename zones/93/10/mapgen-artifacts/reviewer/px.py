from PIL import Image
im=Image.open('views/findings/F004/map-F004-1015-889-1144-1018-x8-grid.png').convert('RGB')
import glob
print(im.size)
def at(x,y):
    a=[im.getpixel((int((x-1015)*8)+i,int((y-889)*8)+j)) for i in range(0,6,2) for j in range(0,6,2)]
    return '#%02x%02x%02x'%tuple(sorted(c[k] for c in a)[4] for k in range(3))
for n,x,y in [('deck',1070,954),('deck',1077,953),('deck',1085,954),('deck',1092,954),('ramp w',1062,953),('ramp e',1098,953),('floor N of lift',1080,940),('floor E',1104,953),('floor W',1055,954),('floor W2',1055,960),('floor S',1050,998),('floor S2',1090,1000),('open',1030,1010),('pillar2',1041,945),('pillar3',1073,1006),('paper out',1130,920),('terrace',1050,924)]: print(n,x,y,at(x,y))
