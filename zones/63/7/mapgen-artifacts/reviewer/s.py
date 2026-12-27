from PIL import Image
def s(f,ox,oy,z,pts):
    im=Image.open(f).convert('RGB')
    for x,y in pts:
        c=[im.getpixel((int((x-ox)*z)+i,int((y-oy)*z)+j)) for i in range(-2,3) for j in range(-2,3)]
        print((x,y),[round(sum(p[k] for p in c)/len(c)) for k in range(3)])
v='views/'
s(v+'map-964-1336-1036-1400-x12.png',964,1336,12,[(992,y) for y in (1337,1339,1341,1342,1346,1347,1350,1355)])
s(v+'map-1080-892-1152-956-x12.png',1080,892,12,[(1119,y) for y in (893,895,897,900,906)]+[(x,928) for x in(1083,1091,1097)])
s(v+'map-64-64-1984-1984-x1.png',64,64,1,[(992,1235),(992,1260),(992,1290),(990,1320),(990,1335),(990,1350),(895,832),(960,930),(864,1040),(1056,1185)])
