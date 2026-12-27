import json,math
from PIL import Image
def H(t):
    m=json.load(open(f'heightmap.{t}.json'))['height'];im=Image.open(f'heightmap.{t}.webp').convert('RGB')
    return lambda x,y:m['min']+im.getpixel((int(x),int(y)))[0]/255*(m['max']-m['min'])
for t in('turn2','turn5'):
    h=H(t);print(t,'r 14..30')
    for deg in range(0,360,45):
        a=math.radians(deg);print(deg,' '.join('%.1f'%h(1024+r*math.cos(a),1024+r*math.sin(a)) for r in range(14,31)))
h=H('base')
print('door, y 1006..1042')
for x in(1208,1212,1214,1216,1218,1220,1224): print(x,' '.join('%.1f'%h(x,y) for y in range(1006,1043,2)))
