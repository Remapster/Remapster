from PIL import Image
im=Image.open('heightmap.caves.webp').convert('RGBA'); 
print([im.getpixel(p) for p in [(1024,975),(985,1085),(1255,1500)]])
import struct
# find encoding: expected -9.97,-0.5,-3.3 ; range -35.77..60.33
def H(x,y):
    r=im.getpixel((int(x),int(y)))[0]; return round(-35.77+r/255*96.1,1)
print('central stepped tunnel', [((x,y),H(x,y)) for x,y in [(1024,975),(1024,990),(1022,1000),(1018,1008),(1008,1018),(1000,1026),(990,1036),(988,1046),(988,1058),(988,1068),(985,1085)]])
print('north-east stepped tunnel', [((x,y),H(x,y)) for x,y in [(1440,890),(1441,905),(1441,915),(1441,925),(1441,935),(1440,945),(1430,952),(1420,962),(1415,975),(1412,990),(1408,1010)]])
print('W chamber corner', [((x,y),H(x,y)) for x,y in [(570,985),(582,975),(590,965),(600,955),(606,948)]])
