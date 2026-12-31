import re,sys
B='rm-s-wall_built'
def wall(i,d): return f'<path id="{i}" class="{B}" data-layer="walls" d="{d}"/>'
def fl(i,d,l='floor-L0',x=''): return f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}" {x}d="{d}"/>'
def build(full):
    W,E=(1248,1235) if full else (1085,1136)
    hall='1037,968 1053,974 1065,983 1074,995 1080,1009 1082,1024 1080,1039 1074,1053 1065,1065 1053,1074 1037,1080 1037,1120 1056,1120 1056,1184 992,1184 992,1120 1011,1120 1011,1080 995,1074 983,1065 974,1053 968,1039 966,1024 968,1009 974,995 983,983 995,974 1011,968 1011,909'
    h='M1037,909 '+' '.join('L'+p for p in hall.split())
    south_w=' L883,1248 L864,1248 L864,1312 L928,1312 L928,1248 L909,1248' if full else ' L883,1085 L909,1085'
    floor='M883,883 L1165,883 L1165,967 L1178,967 L1178,1018 L1126,1018 L1126,967 L1139,967 L1139,909 '+h.replace('M','L',1)+' L909,909'+(' L909,1248 L928,1248 L928,1312 L864,1312 L864,1248 L883,1248 Z' if full else ' L909,1085 L883,1085 Z')
    east='M1139,1018 L1165,1018 '+('L1165,1261 L1120,1261 L1120,1235 L1139,1235 Z' if full else 'L1165,1136 L1139,1136 Z')
    g={}
    g['north-corridor']=('North corridor',[fl('floor-1',floor),
      wall('wall-t62bc6','M883,883 L1165,883')])
    g['west-corridor']=('West corridor',[wall('wall-t407eb',f'M883,883 L883,{W}'),
      wall('wall-t8555f',f'M1011,909 L909,909 L909,{W}')])
    g['rift-hall']=('Rift hall',[wall('wall-td2301',h)])
    g['warp-hall']=('Warp hall',[fl('floor-2','M1010,1145 L1038,1145 L1038,1172 L1010,1172 Z','floor-L1'),
      wall('ledge-t17c9e','M1018,1136 L1018,1145 L1010,1145 L1010,1172 L1038,1172 L1038,1145 L1030,1145 L1030,1136')])
    g['east-hall']=('East hall',[wall('wall-td709c','M1165,883 L1165,967'),
      wall('wall-t1f3d5','M1037,909 L1139,909 L1139,967 L1126,967 L1126,1018 L1178,1018 L1178,967 L1165,967')])
    ec=[fl('floor-3',east),wall('wall-t15a6d',f'M1139,1018 L1139,{E}'),wall('wall-t5f9c8',f'M1165,1018 L1165,{E}')]
    g['east-corridor']=('East corridor',ec)
    if full:
        g['west-corridor'][1].append(wall('wall-t550f7','M883,1248 L864,1248 L864,1312 L928,1312 L928,1248 L909,1248'))
        ec.append(wall('wall-tea003','M1139,1235 L1120,1235 L1120,1261 L1165,1261 L1165,1235'))
    else:
        g['west-corridor'][1].append(fl('floor-4','M883,1085 L909,1085 L909,1133 L883,1133 Z','context','data-covered="no" '))
        ec.append(fl('floor-5','M1139,1136 L1165,1136 L1165,1184 L1139,1184 Z','context','data-covered="no" '))
    return ''.join(f'<g id="{k}" data-name="{n}">\n'+'\n'.join(s)+'\n</g>\n' for k,(n,s) in g.items())
src=open('drawing.svg').read()
for full,out in((0,'out/drawing.svg'),(1,'scratch/drawing-full.svg')):
    open(out,'w').write(src.replace('</defs>\n','</defs>\n'+build(full),1) if '</defs>\n' in src else sys.exit('no defs'))
