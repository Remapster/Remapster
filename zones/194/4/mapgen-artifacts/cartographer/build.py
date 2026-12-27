import re
W='rm-s-wall_built'
def pl(id,pts,closed=False,cls=W,layer='walls',extra=''):
    d='M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if closed else '')
    return f'<path id="{id}" class="{cls}" data-layer="{layer}"{extra} d="{d}"/>'
# round chamber, centre 1376,1056, radius 20, from the way's north side to its south side
q=[(-17,-10),(-14,-14),(-10,-17),(-5,-19),(0,-20),(5,-19),(10,-17),(14,-14),(17,-10),(19,-5),(20,0)]
ring=[(1376+a,1056+b) for a,b in q]; ring=ring+[(x,2112-y) for x,y in ring[-2::-1]]
hallN=[(1178,1006),(1198,986),(1234,986),(1254,1006)]
north=[(976,1050),(976,1040),(986,1040),(986,1008),(976,1008),(976,976),(1008,976),(1008,986),(1040,986),(1040,976),(1072,976),(1072,986),(1104,986),(1104,976),(1136,976),(1136,1008),(1126,1008),(1126,1040),(1136,1040)]
fl=lambda p:[(x,2112-y) for x,y in p]
south=fl(north)
blockW=[(998,1040),(1008,1040),(1008,1072),(998,1072),(998,1104),(1008,1104),(1008,1114),(1040,1114),(1040,1104),(1050,1104),(1050,1072),(1040,1072),(1040,1040),(1050,1040),(1050,1008),(1040,1008),(1040,998),(1008,998),(1008,1008),(998,1008)]
blockE=[(2112-x,y) for x,y in blockW]
sq=lambda x,y:[(x-5,y-5),(x+5,y-5),(x+5,y+5),(x-5,y+5)]
pillars=[('wall-tac6a5',1200,1030),('wall-teca4b',1200,1082),('wall-t5aac1',1232,1030),('wall-t2fb34',1232,1082)]
turnE=[(858,1006),(858,1040),(848,1040),(848,1072),(880,1072),(880,1062)]
turnW=[(870,1006),(870,1040),(880,1040),(880,1050)]
lastN=[(1254,1050),(1296,1050),(1296,1040),(1328,1040),(1328,1050),(1357,1050)]
outer=turnW+north+[(1136,1050),(1178,1050)]+hallN+lastN+ring+fl(lastN)[::-1]+fl(hallN)[::-1]+[(1178,1062),(1136,1062)]+south[::-1]+turnE[::-1]
rings=[outer,blockW,blockE]+[sq(x,y) for _,x,y in pillars]
d=' '.join('M'+' L'.join(f'{x},{y}' for x,y in r)+' Z' for r in rings)
G={}
G['entrance-stairs']=('Entrance stairs',[
 '<path id="floor-901" class="rm-f-floor_built" data-layer="context" data-covered="no" d="M858,920 L870,920 L870,1006 L858,1006 Z"/>'])
G['chamber-grid']=('Chamber grid',[
 f'<path id="floor-902" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{d}"/>',
 pl('wall-td66d8',outer),
 pl('wall-tb143d',blockW,True), pl('wall-t26c08',blockE,True)])
def dev(id,x,y0,y1):  # back edge y0, open front y1
    a,b=x-5,x+5
    lo,hi=min(y0,y1),max(y0,y1)
    return [f'<path id="floor-{id}" class="rm-f-floor_built" data-layer="floor-L1" d="M{a},{lo} L{b},{lo} L{b},{hi} L{a},{hi} Z"/>',
            pl('ledge-'+id,[(a,y1),(a,y0),(b,y0),(b,y1)])]
for i,x,y0,y1 in [('t00eff',992,981,991),('tfa4d2',1120,981,991),('tc9bf1',992,1131,1121),('t3c0c6',1120,1131,1121)]:
    G['chamber-grid'][1].extend(dev(i,x,y0,y1))
G['large-hall']=('Large hall',[pl(i,sq(x,y),True) for i,x,y in pillars]+dev('t9136e',1216,991,1001)+dev('td98dd',1216,1121,1111))
G['large-hall'][1].extend(pl(f'wall-{n}',[(x,y),(x,z)]) for n,x,y,z in [(907,1136,1050,1052),(908,1136,1062,1060),(909,1254,1050,1052),(910,1254,1062,1060)])
s=open('drawing.svg').read()
body='\n'.join(f'<g id="{k}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>' for k,(n,e) in G.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'\n</svg>'))
