import re
src=open('drawing.svg').read(); src=src[:src.index('</defs>')+7]+'\n</svg>'
M=lambda pts:[(1984-x,y) for x,y in pts]
def P(pts,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if close else '')
G=[]
def group(i,name): G.append((i,name,[]))
fn=[0]; wn=[0]
def floor(d,layer='floor-L0'):
    fn[0]+=1
    G[-1][2].append(f'<path id="floor-{fn[0]}" class="rm-f-floor_built" data-layer="{layer}" fill-rule="evenodd" d="{d}"/>')
def wall(d,id=None,layer='walls',cls='rm-s-wall_built'):
    if id is None: wn[0]+=1; id=f'wall-{wn[0]}'
    G[-1][2].append(f'<path id="{id}" class="{cls}" data-layer="{layer}" d="{d}"/>')

group('north-corridor','North Corridor')
floor('M986,588 L998,588 L998,657 L986,657 Z')
floor('M986,576 L998,576 L998,588 L986,588 Z','context')
wall('M986,588 L986,656','wall-t44d77'); wall('M998,588 L998,656','wall-t8023c')

group('arena','Arena')
ch='M976,781 L982,781 L982,814 L976,814 Z M1002,781 L1008,781 L1008,814 L1002,814 Z'
floor('M998,816 A80,80 0 1 0 986,816 Z '+ch)
wall('M998,816 A80,80 0 1 0 986,816','wall-t78869')
for s,ids in ((lambda p:p,('wall-t15382',)),(M,(None,))):
    wall(P(s([(976,781),(976,815)])),ids[0],cls='rm-s-water_edge')
    wall(P(s([(982,781),(982,815)])),cls='rm-s-water_edge')

group('north-terrace','North Terrace')
wall('M966,671 A26,26 0 0 0 1018,671','ledge-tec48e')
wall('M986,697 L986,716','ledge-2')
wall('M998,697 L998,716','ledge-tab373')
wall('M986,656 L986,697','wall-ta9850',layer='walls-hidden')
wall('M998,656 L998,697',layer='walls-hidden')

for side,s,sw,ids in (('west',lambda p:p,0,('ledge-tb7ff7','ledge-te2e4d','ledge-t88161')),('east',M,1,('ledge-t8f785','ledge-t99e3e','ledge-taad8b'))):
    group(side+'-ramp',side.title()+' Ramp')
    a,b=s([(966,671)])[0],s([(931,701)])[0]
    wall(f'M{a[0]},{a[1]} A70,70 0 0 {sw} {b[0]},{b[1]} L'+P(s([(926,706),(925,722)]))[1:],ids[0])
    B=[[(959,674),(962,690),(968,695),(971,687)],[(943,686),(952,697),(957,700),(960,697),(951,679)],[(937,693),(950,702),(950,706),(946,706),(940,703),(934,697)]]
    for pts,i in zip(B,('ledge-t4c67d','ledge-t8f277','ledge-3') if side=='west' else ('ledge-t173c2','ledge-tf628e','ledge-ta96d5')): wall(P(s(pts)),i)
    wall(P(s([(933,708),(933,733),(971,733)])),ids[1])
    wall(P(s([(971,740),(933,740),(931,744),(927,747),(917,747),(913,745)])),ids[2])

group('middle-platform','Middle Platform')
for s,sw,ids in ((lambda p:p,0,('ledge-t1ae1a','ledge-t2c34e','ledge-t119ca')),(M,1,('ledge-ta30a0','ledge-t20271','ledge-t28fe2'))):
    q=lambda x,y:'%d,%d'%s([(x,y)])[0]
    A=f' A21,21 0 0 {sw} '
    wall('M'+q(986,716)+A+q(971,733),ids[0])
    wall('M'+q(971,740)+A+q(975,749)+' L'+P(s([(963,761),(956,761),(952,765),(952,771),(956,775),(962,775),(966,771),(966,766),(979,753)]))[1:]+A+q(988,757)+' L'+q(988,761),ids[2])
    wall(P(s([(988,761),(977,761),(973,765),(973,778),(976,781),(984,781)])),ids[1])
wall('M984,767 L984,773 L1000,773 L1000,767','ledge-1')

group('lower-corridor','Lower Corridor')
floor('M986,815 L998,815 L998,851 L986,851 Z')
wall('M986,816 L986,850','wall-tc5bc8'); wall('M998,816 L998,850','wall-t5812d')
wall('M986,850 L986,874 L998,874 L998,850',layer='walls-hidden')

group('trap-room','Trap Room')
def room(cx,cy): 
    x0,x1,y0,y1=cx-14,cx+14,cy-14,cy+14;c=5
    return x0,x1,y0,y1,c
def roomfull(cx,cy):
    x0,x1,y0,y1,c=room(cx,cy)
    return P([(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)],True)
floor(roomfull(992,864)); floor('M986,877 L998,877 L998,919 L986,919 Z')
wall(P([(986,918),(986,878),(983,878),(978,873),(978,855),(983,850),(1001,850),(1006,855),(1006,873),(1001,878),(998,878),(998,918)]),'wall-tbb5f2')

group('cross-halls','Cross Halls')
hall=[(979,918),(1005,918),(1005,979),(1069,979),(1069,1005),(1005,1005),(1005,1066),(979,1066),(979,1005),(915,1005),(915,979),(979,979)]
floor(P(hall,True))
wall(P([(986,918),(979,918),(979,979),(934,979)]),'wall-t563b3')
wall(P([(998,918),(1005,918),(1005,979),(1050,979)]),'wall-tbbb70')
wall(P([(934,1005),(979,1005),(979,1066),(986,1066)]),'wall-t3e8bf')
wall(P([(1050,1005),(1005,1005),(1005,1066),(998,1066)]),'wall-t43d03')
wall(P([(922,979),(915,979),(915,1005),(922,1005)]),'wall-t7ac8a')
wall(P([(1062,979),(1069,979),(1069,1005),(1062,1005)]),'wall-t75781')

for n,cx,s in (('north-west',928,-1),('north-east',1056,-1),('south-west',928,1),('south-east',1056,1)):
    group(n+'-room',n.replace('-',' ').title().replace(' ','-')+' Room')
    cy=992+65*s if s>0 else 928
    x0,x1,y0,y1,c=room(cx,cy)
    a,b=cx-6,cx+6
    if s<0:
        e=979; near,far=y1,y0; k=-1
    else:
        e=1005; near,far=y0,y1; k=1
    floor(roomfull(cx,cy)); floor(P([(a,e-k),(b,e-k),(b,near+k),(a,near+k)],True))
    wall(P([(a,e),(a,near),(x0+c,near),(x0,near+k*c),(x0,far-k*c),(x0+c,far),(x1-c,far),(x1,far-k*c),(x1,near+k*c),(x1-c,near),(b,near),(b,e)]),
      {'north-east':'wall-t3a58b'}.get(n))

group('entrance-corridor','Entrance Corridor')
floor(P([(986,1065),(998,1065),(998,1178),(1024,1178),(1024,1190),(986,1190)],True))
floor(P([(1024,1178),(1060,1178),(1060,1190),(1024,1190)],True),'context')
wall(P([(986,1066),(986,1190),(1024,1190)]),'wall-td82fd')
wall(P([(998,1066),(998,1178),(1024,1178)]),'wall-tb6104')

body=''.join(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>\n' for i,n,e in G)
open('out/drawing.svg','w').write(src.replace('</svg>',body+'</svg>'))
