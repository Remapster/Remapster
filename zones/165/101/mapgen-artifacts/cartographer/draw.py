m=lambda pts:[(x,2048-y) for x,y in pts]
d=lambda pts,z='':'M'+' L'.join(f'{x},{y}' for x,y in pts)+z
out=[]
def g(i,n,items):
    out.append(f'<g id="{i}" data-name="{n}">')
    for id_,cls,layer,p,z in items: out.append(f'<path id="{id_}" class="{cls}" data-layer="{layer}" d="{d(p,z)}"/>')
    out.append('</g>')
W='rm-s-wall_built';F='rm-f-floor_built'
ringA=[(643,949),(737,869),(796,848),(858,848),(916,869),(964,909),(995,963),(1000,992),(1000,1002),(1015,1002)]
ledge=[(624,949),(624,989)]
stair=[(624,989),(700,989)]
g('west-hall','West Hall',[
 ('floor-1',F,'floor-L0',[(368,949),(624,949),(624,1099),(368,1099)],' Z'),
 ('wall-1',W,'walls',[(624,949),(368,949),(368,1099),(624,1099)],''),
])
g('throne-room','Throne Room',[
 ('floor-2',F,'floor-L0',[(624,949)]+ringA+m(ringA)[::-1]+[(624,1099)],' Z'),
 ('wall-t8b696',W,'walls',[(624,949)]+ringA[:4],''),
 ('wall-t8db69',W,'walls',ringA[3:],''),
 ('wall-tc3d1c',W,'walls',[(624,1099)]+m(ringA[:4]),''),
 ('wall-ta7c6c',W,'walls',m(ringA[3:]),''),
 ('ledge-t884ea',W,'walls',ledge,''),('ledge-taaa9d',W,'walls',stair,''),
 ('ledge-t09b2c',W,'walls',m(ledge),''),('ledge-t813dd',W,'walls',m(stair),''),
])
par=[(972,864),(1078,864),(1113,883),(1188,958),(1255,990),(1535,990),(1570,971),(1605,944),(1641,971),(1676,989)]
west=[(972,883),(1015,883),(1015,1002)]
arc=[(1015,883),(1044,883),(1077,893),(1106,909),(1133,933),(1151,960),(1161,984),(1165,1000),(1165,1013)]
g('terrace','Terrace',[
 ('floor-3',F,'floor-L0',par+m(par)[::-1]+m(west)+west[::-1],' Z'),
 ('wall-t84180',W,'walls',par[:5],''),('wall-t9dd2b',W,'walls',par[4:],''),
 ('wall-t4bd9a',W,'walls',m(par[:5]),''),('wall-t35375',W,'walls',m(par[4:]),''),
 ('wall-2',W,'walls',[par[-1],m(par)[-1]],''),
 ('wall-tfd64b',W,'walls',[(972,864)]+west,''),('wall-td651c',W,'walls',m([(972,864)]+west),''),
 ('wall-t131df',W,'walls',arc,''),('wall-t37057',W,'walls',m(arc),''),
])
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))
