import re
W='rm-s-wall_built'
G={}
def area(i,n): G[i]=(n,[])
def wall(g,i,d): G[g][1].append(f'<path id="{i}" class="{W}" data-layer="walls" d="{d}"/>')
def floor(g,i,d,l='floor-L0',x=''): G[g][1].insert(0,f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}"{x} d="{d}"/>')
def plat(g,i,x0,y0,x1,y1): G[g][1].append(f'<path id="floor-{i}" class="rm-f-floor_built" data-layer="floor-L1" d="M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z"/>')
area('north-rooms','North rooms');area('west-wing','West wing');area('middle-chamber','Middle chamber');area('east-wing','East wing');area('entrance','Entrance')

g='north-rooms'
floor(g,'floor-north','M858,784 L858,752 L848,752 L848,720 L858,720 L858,691 A20,20 0 1 1 870,691 L870,720 L880,720 L880,752 L870,752 L870,784 Z')
plat(g,'platform-north',860,728,868,736)
wall(g,'wall-tb9646','M858,783 L858,752 L848,752 L848,720 L858,720')
wall(g,'wall-ta4003','M870,783 L870,752 L880,752 L880,720 L870,720')
wall(g,'wall-t7424c','M870,720 L870,691 A20,20 0 1 0 858,691 L858,720')
wall(g,'wall-t0a862','M860,736 L860,728 L868,728 L868,736')

def pair(g,cx,north,ids):
    a,b,c=ids
    if north: o,i,s=739,758,745
    else: o,i,s=861,842,855
    wall(g,a,f'M{cx-6},{i} L{cx-22},{i} L{cx-22},{o} L{cx+22},{o} L{cx+22},{i} L{cx+6},{i}')
    wall(g,b,f'M{cx-6},{o} L{cx-6},{s}'); wall(g,c,f'M{cx+6},{o} L{cx+6},{s}')
def pf(cx,north,rev):
    # floor of a corridor with its two cells, from one wing corner to the other
    o,i,y=(739,758,784) if north else (861,842,816)
    p=[(cx-6,y),(cx-6,i),(cx-22,i),(cx-22,o),(cx+22,o),(cx+22,i),(cx+6,i),(cx+6,y)]
    return p[::-1] if rev else p
def poly(p): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+' Z'

g='west-wing'
hole=lambda x:f' M{x},797 L{x},803 L{x+6},803 L{x+6},797 Z'
floor(g,'floor-west',poly([(851,784)]+pf(928,1,0)+[(941,784),(941,816)]+pf(928,0,1)+pf(864,0,1)+[(851,816)])+hole(893))
plat(g,'platform-west-1',860,796,868,804);plat(g,'platform-west-2',924,796,932,804)
wall(g,'wall-tf7948','M858,847 L858,816 L851,816 L851,784 L859,784')
wall(g,'wall-tabafd','M869,784 L922,784 L922,753')
wall(g,'wall-tf04dd','M870,847 L870,816 L922,816 L922,847')
wall(g,'wall-t39d12','M934,753 L934,784 L941,784 L941,794')
wall(g,'wall-td7e6c','M941,806 L941,816 L934,816 L934,847')
pair(g,928,1,('wall-t0cc0f','wall-tb94c9','wall-t19b4e'))
pair(g,864,0,('wall-t83979','wall-t16a25','wall-tf5d2d'))
pair(g,928,0,('wall-tf6d5a','wall-td310b','wall-te3853'))
wall(g,'wall-tb1ebc','M868,796 L860,796 L860,804 L868,804')
wall(g,'wall-ta679c','M924,796 L932,796 L932,804 L924,804')
wall(g,'wall-t0dc34','M893,797 L899,797 L899,803 L893,803 Z')

g='middle-chamber'
floor(g,'floor-middle','M941,794 L1040,794 L1040,784 L1072,784 L1072,794 L1171,794 L1171,806 L1072,806 L1072,816 L1062,816 L1062,850 L1050,850 L1050,816 L1040,816 L1040,806 L941,806 Z')
plat(g,'platform-middle',1052,784,1060,795)
wall(g,'wall-td13cb','M941,794 L1040,794 L1040,784 L1072,784 L1072,794')
wall(g,'wall-td8cc7','M1072,794 L1171,794')
wall(g,'wall-t52786','M941,806 L1040,806 L1040,816 L1050,816 L1050,850')
wall(g,'wall-tf411c','M1171,806 L1072,806 L1072,816 L1062,816 L1062,850')
wall(g,'wall-tc0672','M1052,784 L1052,795')
wall(g,'wall-t7ffec','M1060,784 L1060,795')

g='east-wing'
floor(g,'floor-east',poly([(1171,784)]+pf(1184,1,0)+pf(1248,1,0)+[(1261,784),(1261,816)]+pf(1248,0,1)+pf(1184,0,1)+[(1171,816)])+hole(1213))
plat(g,'platform-east-1',1180,796,1188,804);plat(g,'platform-east-2',1244,796,1252,804)
wall(g,'wall-tb3984','M1171,794 L1171,784 L1178,784 L1178,753')
wall(g,'wall-t3d98c','M1171,806 L1171,816 L1178,816 L1178,847')
wall(g,'wall-t41191','M1190,847 L1190,816 L1242,816 L1242,847')
wall(g,'wall-t305fc','M1190,753 L1190,784 L1242,784 L1242,753')
wall(g,'wall-t8f4cf','M1254,847 L1254,816 L1261,816 L1261,784 L1254,784 L1254,753')
pair(g,1184,1,('wall-te6269','wall-tda554','wall-t75d71'))
pair(g,1248,1,('wall-t226bc','wall-tfdb1f','wall-t3e1f8'))
pair(g,1184,0,('wall-t3f7dd','wall-t9dcff','wall-t6c5d5'))
pair(g,1248,0,('wall-t36f0b','wall-t0607d','wall-te698c'))
wall(g,'wall-t7524e','M1188,796 L1180,796 L1180,804 L1188,804')
wall(g,'wall-t6f65c','M1244,796 L1252,796 L1252,804 L1244,804')
wall(g,'wall-tb709a','M1213,797 L1219,797 L1219,803 L1213,803 Z')

floor('entrance','floor-entrance','M1050,850 L1062,850 L1062,922 L1050,922 Z','context')

s=open('drawing.svg').read()
b=''.join(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>\n' for i,(n,e) in G.items())
open('out/drawing.svg','w').write(s.replace('</svg>',b+'</svg>'))
