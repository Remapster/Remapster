from PIL import Image
import sys
im=Image.open(sys.argv[1]).convert('RGB')
for n,x,y in [('paper',890,880),('west pocket',924,930),('west pocket s',925,938),('north pocket',982,859),('north pocket e',990,860),('east pocket',1060,922),('east pocket s',1060,930),('west bay n',930,912),('main',1000,940),('main edge',932,900),('shed',1013,921),('pillar',978,882),('tunnel n',992,1025),('small cavern',1025,1080),('tun e',1058,1140),('tun s',1030,1185),('tun w',992,1160),('tun top',970,1119),('way on',945,1119),('inside loop',1020,1140)]:
    print(n,(x,y),'#%02x%02x%02x'%im.getpixel((int((x-832)*4),int((y-832)*4))))
print(im.size)
