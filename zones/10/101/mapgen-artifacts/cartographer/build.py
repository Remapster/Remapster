import re
W='rm-s-wall_built'
def mir(d): # mirror about x=1024 (the hall is symmetrical)
    return re.sub(r'(\d+),(\d+)',lambda m:f'{2048-int(m[1])},{m[2]}',d)
out={}
def add(a,layer,id,d,cls=W,extra=''):
    out.setdefault(a,[]).append(f'  <path id="{id}" class="{cls}" data-layer="{layer}"{extra} d="{d}"/>')
F='rm-f-floor_built'; P=' data-pit="1"'
# floors
gh='great-hall'
add(gh,'floor-L2','floor-arena','M901,742 L1147,742 L1147,988 L901,988 Z',F)
add(gh,'floor-L2','floor-channel-west','M992,566 L1006,566 L1006,706 L989,723 L989,742 L975,742 L975,723 L992,706 Z',F)
add(gh,'floor-L2','floor-channel-east',mir('M992,566 L1006,566 L1006,706 L989,723 L989,742 L975,742 L975,723 L992,706 Z'),F)
wp='M690,586 L774,586 L774,815 L948,815 L954,821 L954,830 L971,846 L971,883 L954,900 L954,909 L948,914 L774,914 L774,950 L690,950 Z'
add(gh,'floor-L3','floor-arm-west',wp,F); add(gh,'floor-L3','floor-arm-east',mir(wp),F)
sp='sw-antechamber'; se='se-passage'
add(gh,'floor-L3','floor-arm-south','M974,1131 L974,941 L980,935 L989,935 L1005,918 L1043,918 L1059,935 L1068,935 L1074,941 L1074,1131 L1097,1136 L1130,1150 L1179,1150 L1179,1234 L869,1234 L869,1150 L918,1150 L951,1136 Z',F)
add(sp,'floor-L3','floor-sw-antechamber','M901,1234 L971,1234 L971,1463 L584,1463 L584,1516 L408,1516 L408,1340 L584,1340 L584,1393 L901,1393 Z',F)
add(se,'floor-L3','floor-se-passage','M1077,1234 L1147,1234 L1147,1393 L1517,1393 L1517,1252 L1587,1252 L1587,1428 L1581,1444 L1569,1457 L1552,1463 L1077,1463 Z',F)
rf='M690,601 L373,601 L373,1375 L866,1375 L866,1305 L443,1305 L443,671 L690,671 Z'
add('ramp-west','floor-L0','floor-ramp-west',rf,F); add('ramp-east','floor-L0','floor-ramp-east',mir(rf),F)
eh='entrance-hall'
add(eh,'floor-L0','floor-entrance-hall','M866,1270 L901,1270 L901,1234 L971,1234 L971,1270 L1077,1270 L1077,1234 L1147,1234 L1147,1270 L1182,1270 L1182,1586 L866,1586 Z',F)
# pits: their closed lines are the edges of the platforms and the hall's walls
nw='M690,586 L690,583 L707,566 L992,566 L992,706 L975,723 L975,742 L901,742 L901,815 L774,815 L774,586 Z'
sw='M690,950 L774,950 L774,914 L901,914 L901,988 L974,988 L974,1131 L951,1136 L918,1150 L869,1150 L869,1234 L690,1234 Z'
for n,d in(('nw',nw),('ne',mir(nw)),('sw',sw),('se',mir(sw)),('n','M1006,566 L1042,566 L1042,706 L1059,723 L1059,742 L989,742 L989,723 L1006,706 Z')):
    add(gh,'walls','wall-pit-'+n,d,extra=P)
# ends of the arms over the arena
a='M901,815 L948,815 L954,821 L954,830 L971,846 L971,883 L954,900 L954,909 L948,914 L901,914'
add(gh,'walls','ledge-tfa9a6',a); add(gh,'walls','ledge-t79a00',mir(a))
add(gh,'walls','ledge-t3cc0a','M974,988 L974,941 L980,935 L989,935 L1005,918 L1043,918 L1059,935 L1068,935 L1074,941 L1074,988')
add(gh,'walls-hidden','ledge-arena-west','M901,815 L901,914'); add(gh,'walls-hidden','ledge-arena-east','M1147,815 L1147,914')
# hall wall where floor lies along it
# north ends of the channels, at the hall's north wall
add(gh,'walls','wall-t50417','M992,566 L1006,566 M1042,566 L1056,566')
# upper passages
add(sp,'walls','wall-t1a78b','M869,1234 L901,1234 L901,1393 L584,1393 L584,1340 L408,1340 L408,1516 L584,1516 L584,1463 L971,1463 L971,1234 L1077,1234 L1077,1463 L1552,1463 L1569,1457 L1581,1444 L1587,1428 L1587,1252 L1517,1252 L1517,1393 L1147,1393 L1147,1234 L1179,1234')
add(sp,'walls','wall-t39640','M901,1252 L923,1252'); add(sp,'walls','wall-t6d729','M949,1252 L971,1252')
add(se,'walls','wall-t74361','M1077,1252 L1147,1252')
# ramps
add('ramp-west','walls','wall-te2f80','M690,586 L690,601 L373,601 L373,1375 L408,1375')
add('ramp-west','walls','wall-t92487','M584,1375 L866,1375')
add('ramp-west','walls','wall-t1d135','M690,950 L690,671 L443,671 L443,1305 L866,1305')
add('ramp-west','walls-hidden','wall-t3959a','M408,1375 L584,1375')
add('ramp-east','walls','wall-tf913a','M1358,586 L1358,601 L1675,601 L1675,1375 L1587,1375')
add('ramp-east','walls','wall-ramp-east-s','M1517,1375 L1182,1375')
add('ramp-east','walls','wall-t34c66','M1358,950 L1358,671 L1605,671 L1605,1305 L1587,1305')
add('ramp-east','walls','wall-t79ca6','M1517,1305 L1182,1305')
add('ramp-east','walls-hidden','wall-t0b83a','M1517,1305 L1587,1305'); add('ramp-east','walls-hidden','wall-t33f3d','M1517,1375 L1587,1375')
# entrance hall
add(eh,'walls','wall-t752ab','M901,1270 L866,1270 L866,1327'); add(eh,'walls','wall-hall-nw','M866,1353 L866,1393')
add(eh,'walls','wall-t15ecf','M971,1270 L1077,1270')
add(eh,'walls','wall-entrance-ne','M1147,1270 L1182,1270 L1182,1327'); add(eh,'walls','wall-entrance-e','M1182,1353 L1182,1393')
add(eh,'walls','wall-te5b99','M866,1463 L866,1586 L1182,1586 L1182,1463')
add(eh,'walls-hidden','wall-entrance-w-under','M866,1393 L866,1463'); add(eh,'walls-hidden','wall-entrance-e-under','M1182,1393 L1182,1463')
add(eh,'walls','ledge-t962c5','M1007,1448 L1007,1479 L986,1479 L986,1556 L1062,1556 L1062,1479 L1041,1479 L1041,1448')
names={'great-hall':'Great Hall','sw-antechamber':'South-west Antechamber','se-passage':'South-east Passage','ramp-west':'West Ramp','ramp-east':'East Ramp','entrance-hall':'Entrance Hall'}
DAIS='M1007,1448 L1041,1448 L1041,1479 L1062,1479 L1062,1556 L986,1556 L986,1479 L1007,1479 Z'
s=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n</svg>\n'
order=['ramp-west','ramp-east','entrance-hall','great-hall','sw-antechamber','se-passage']
n=0
for k in order:
    for i,l in enumerate(out[k]):
        m=re.search(r'id="((floor|wall|ledge)-[^"]*)"',l)
        if not re.fullmatch(r'(wall|ledge)-t[0-9a-f]{5}',m[1]):
            n+=1; print(m[1],'->',f'{m[2]}-{n}'); out[k][i]=l.replace(m[1],f'{m[2]}-{n}')
i=next(i for i,l in enumerate(out[eh]) if 'data-layer="walls"' in l)
out[eh].insert(i,f'  <path id="floor-25" class="{F}" data-layer="floor-L1" d="{DAIS}"/>')
g='\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(out[k])+'\n</g>' for k in order)
open('out/drawing.svg','w').write(s.replace('</svg>',g+'\n</svg>'))
