import re
P='rm-f-paper rm-s-detail'
L='rm-s-detail'
o=[]
def path(i,d,layer='landmarks',c='rm-f-paper rm-s-building'): o.append(f'<path id="{i}" data-layer="{layer}" class="{c}" d="{d}"/>')
# bow steps
for n,y in enumerate((787,812,838),1): path(f'stair-bow-{n}',f'M922,{y} L1126,{y}','stairs','rm-s-stair')
# logs under the deck, open where they go under it
path('log-west-bow','M736,888 L736,470 L800,470 L800,529',c=L)
path('log-east-bow','M1312,888 L1312,470 L1248,470 L1248,529',c=L)
path('log-west-stern','M736,1096 L736,1466 L800,1466 L800,1404',c=L)
path('log-bow-1','M896,529 L896,493 L947,493 L947,529',c=L)
path('log-bow-2','M1101,529 L1101,493 L1152,493 L1152,529',c=L)
for n,(a,b,y) in enumerate(((736,704,624),(736,704,829),(736,704,1136),(736,704,1341),(1312,1344,624),(1312,1344,829)),1):
    path(f'beam-{n}',f'M{a},{y} L{b},{y} L{b},{y+20} L{a},{y+20}',c=L)
# stern: frames, wall behind the cabin, wheel
path('stern-frame','M922,1402 L922,1539 L947,1539 L947,1312 L1101,1312 L1101,1539 L1127,1539 L1127,1491 L1306,1491 L1306,1402',c='rm-s-building')
path('stern-inner','M1127,1301 L1127,1491 M1152,1404 L1152,1450 L1283,1450 L1283,1404',c='rm-s-detail')
path('wheel-axle','M947,1438 L1101,1438 L1101,1454 L947,1454 Z')
path('wheel','M960,1318 L1088,1318 L1088,1574 L960,1574 Z')
path('wheel-blades',' '.join(f'M960,{y} L1088,{y}' for y in(1334,1362,1390,1446,1502,1530,1558))+' M980,1318 L980,1574 M1068,1318 L1068,1574',c='rm-s-detail')
# posts at the deck's edge
for n,(x,y) in enumerate(((781,544),(1267,544),(781,774),(1267,774),(781,877),(1267,877),(781,1107),(781,1389)),1):
    path(f'post-{n}',f'M{x-5},{y-5} L{x+5},{y-5} L{x+5},{y+5} L{x-5},{y+5} Z','decorations',P)
s=open('decor.svg').read()
s=s.replace('data-name="Deck">\n','data-name="Deck">\n'+'\n'.join(o)+'\n')
open('out/decor.svg','w').write(s)
