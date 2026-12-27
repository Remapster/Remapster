import re
W='rm-s-wall_built'
def pl(id,d,layer='walls',cls=W,x=''): return f'<path id="{id}" class="{cls}" data-layer="{layer}" d="{d}"{x}/>'
def fl(id,d,layer='floor-L0',x=''): return pl(id,d+' Z',layer,'rm-f-floor_built',x)
U=' data-unreached="1"'
A=[]
def g(id,name,*e): A.append(f'<g id="{id}" data-name="{name}">\n'+'\n'.join(e)+'\n</g>')
g('bow','Bow',
 fl('floor-bow','M872,532 L872,528 L966,420 L1024,404 L1082,420 L1176,528 L1176,532'),
 pl('wall-bow','M872,532 L872,528 L966,420 L1024,404 L1082,420 L1176,528 L1176,532',x=U),
 pl('wall-tea8ab','M973,532 L973,449 L1024,434 L1075,449 L1075,532',x=U))
g('bridge','Bridge',
 fl('floor-bridge','M872,532 L1176,532 L1176,690 L1226,690 L1226,797 L822,797 L822,690 L872,690'),
 pl('wall-rail','M872,532 L1176,532'),
 pl('wall-t359d0','M973,690 L973,797 L822,797 L822,690 L872,690 L872,532'),
 pl('wall-t8ffd7','M1075,690 L1075,797 L1226,797 L1226,690 L1176,690 L1176,532'))
g('side-rooms','Side rooms and landing',
 fl('floor-side-rooms','M822,797 L1226,797 L1226,944 L1129,944 L1129,891 L919,891 L919,944 L822,944'),
 pl('wall-door-west','M822,944 L832,944'),
 pl('wall-door-east','M1226,944 L1216,944'),
 pl('wall-block-west','M909,944 L973,944'),
 pl('wall-block-east','M1139,944 L1075,944'),
 pl('wall-landing-west','M919,944 L919,891 L973,891'),
 pl('wall-landing-east','M1129,944 L1129,891 L1075,891'),
 pl('wall-t15504','M973,891 L1075,891','walls-hidden'))
g('deck-stairs','Stairs to the Main Deck',
 fl('floor-deck-stairs','M973,891 L1075,891 L1075,1055 L973,1055'),
 fl('floor-deck-stairs-top','M973,869 L1075,869 L1075,891 L973,891','floor-L1'),
 pl('wall-stairs-west','M973,869 L973,1055'),
 pl('wall-stairs-east','M1075,869 L1075,1055'))
g('corridor','Corridor',
 fl('floor-corridor','M822,944 L973,944 L973,1055 L1075,1055 L1075,944 L1226,944 L1226,1000 L1344,1000 L1344,1096 L1226,1096 L1226,1147 L1075,1147 L1075,1254 L973,1254 L973,1147 L822,1147 L822,1096 L704,1096 L704,1000 L822,1000'),
 pl('wall-t5c2c9','M822,797 L822,1000 L704,1000 L704,1096 L822,1096 L822,1147 L973,1147 L973,1312 L872,1312'),
 pl('wall-t97556','M1226,797 L1226,1000 L1344,1000 L1344,1096 L1226,1096 L1226,1147 L1075,1147 L1075,1312 L1176,1312'))
g('saloon','Saloon',
 fl('floor-saloon','M973,1254 L1075,1254 L1075,1312 L1176,1312 L1176,1664 L872,1664 L872,1312 L973,1312'),
 pl('wall-t8735e','M872,1312 L872,1664 L1176,1664 L1176,1312'),
 pl('wall-door-a','M973,1254 L983,1254'),
 pl('wall-door-b','M1075,1254 L1065,1254'))
s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n'+'\n'.join(A)+'\n</svg>\n'
open('out/drawing.svg','w').write(s)
n={'wall':0,'floor':0}
def r(m):
    k=m[1]
    if re.fullmatch(r't[0-9a-f]{5}',m[2]): return m[0]
    n[k]+=1; return f'id="{k}-{n[k]}"'
s=re.sub(r'id="(wall|floor)-([\w-]+)"',r,s)
open('out/drawing.svg','w').write(s)
