import re
W="rm-s-wall_built"
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def d(p,close=False): return 'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if close else '')
mir=lambda p:[(2048-x,y) for x,y in p]
sh=lambda k:(lambda p:[(x+k,y) for x,y in p])
corner=P("832,1040 832,1008 827,997 816,992 782,992")
outer=P("782,992 736,992 720,976 720,784 768,736 960,736 976,752 976,798")
north=P("976,798 976,832 981,843 992,848 1024,848")
south=P("1024,912 984,912 974,923 946,923 936,912 912,912 901,917 896,928 896,951 907,960 907,992 896,1001 896,1040")
rim=P("924,846 866,846 856,852 838,870 831,880 831,940")
la=P("910,798 976,798"); lc=P("782,926 782,992")
def line(i,p,extra=''): return f'<path id="{i}" class="{W}" data-layer="walls"{extra} d="{d(p)}"/>'
def hall(gid,name,f,ids):
    fl=corner+outer[1:]+north[1:]+south
    o=[f'<g id="{gid}" data-name="{name}">',f'<path id="floor-{gid}" class="rm-f-floor_built" data-layer="floor-L0" d="{d(f(fl),True)}"/>']
    for i,p in zip(ids,(corner,outer,north,south,rim,la,lc)): o.append(line(i,f(p)))
    return o
room=P("852,1040 828,1040 828,1157 812,1157 774,1224 797,1264 820,1252 826,1262 803,1274 826,1314 902,1314 925,1274 902,1262 908,1252 931,1264 954,1224 916,1157 900,1157 900,1040 876,1040")
def tele(gid,name,k):
    f=sh(k)
    a=P("847,1172 829,1185 805,1224 842,1287 886,1287 923,1224 899,1185 881,1172 881,1205")
    pit=d(f(a))+f' A31,31 0 1 1 {847+k},1205 Z'
    deck=d(f(P("847,1205 847,1120 881,1120 881,1205")))+f' A31,31 0 1 1 {847+k},1205 Z'
    s=gid.split('-')[0]
    # the lower floor runs on under the bridge as far as the shaft's edge
    hole=d(f(P("847,1172 829,1185 805,1224 842,1287 886,1287 923,1224 899,1185 881,1172")),True)
    return [f'<g id="{gid}" data-name="{name}">',
     f'<path id="floor-{gid}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{d(f(room),True)} {hole}"/>',
     f'<path id="bridge-{s}" class="rm-f-floor_built" data-layer="floor-L1" d="{deck}"/>',
     line('wall-tefb4e' if k==0 else 'wall-t5e923',f(room)),
     f'<path id="wall-shaft-{s}" class="{W}" data-layer="walls" data-pit="1" d="{pit}"/>',
     line(f'wall-rail-{s}-w',f(P("847,1172 847,1120"))), line(f'wall-rail-{s}-e',f(P("881,1172 881,1120")))]
o=hall('west-hall','West Hall',lambda p:p,['wall-t2b21b','wall-t89f7b','wall-t3c2f3','wall-t657ea','ledge-tb7f0f','ledge-west-n','ledge-west-s'])
o+=[line('wall-arch-n',P("1024,848 1024,868")),line('wall-arch-s',P("1024,892 1024,912")),'</g>']
o+=hall('east-hall','East Hall',mir,['wall-t11b8c','wall-tfd4ef','wall-ta5d95','wall-t1460d','ledge-tc31e9','ledge-east-n','ledge-east-s'])+['</g>']
o+=tele('west-teleporter','West Teleporter',0)+['</g>']+tele('east-teleporter','East Teleporter',320)+['</g>']
t=open('out/drawing.svg').read(); t=t[:t.index('</defs>')+7]+'\n'+'\n'.join(o)+'\n</svg>\n'
open('out/drawing.svg','w').write(t)
n={'floor-west-hall':'floor-1','floor-east-hall':'floor-2','floor-west-teleporter':'floor-3','floor-east-teleporter':'floor-4','bridge-west':'floor-5','bridge-east':'floor-6',
'wall-arch-n':'wall-1','wall-arch-s':'wall-2','wall-shaft-west':'wall-3','wall-shaft-east':'wall-4','wall-rail-west-w':'wall-5','wall-rail-west-e':'wall-6','wall-rail-east-w':'wall-7','wall-rail-east-e':'wall-8','wall-tefb4e':'wall-9','wall-t5e923':'wall-10',
'ledge-west-n':'ledge-1','ledge-west-s':'ledge-2','ledge-east-n':'ledge-3','ledge-east-s':'ledge-4'}
for a,b in n.items(): t=t.replace(f'id="{a}"',f'id="{b}"')
open('out/drawing.svg','w').write(t)
