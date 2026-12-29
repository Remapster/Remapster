import json
c=json.load(open('scratch/coast.json'))
exec(open('scratch/points.py').read())
for k,v in RAW.items(): c[k]=v
def swap(k,old,new):
    a,z,q=c[k]; q=[tuple(x) for x in q]; i=q.index(old[0]); assert q[i:i+len(old)]==old,(k,q[max(0,i-3):i+5]); c[k]=(a,z,q[:i]+new+q[i+len(old):])
exec(open('scratch/fix.py').read())
def d(p,z=0): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
wayW=[(1034,955),(1036,963),(1035,971),(1037,979),(1036,991)]
top=[(1036,991),(1028,993),(1012,992),(996,994),(979,993),(965,994),(961,999),(962,1008),(960,1016)]
west1=[(960,1016),(966,1018),(968,1024),(969,1031)]
west2=[(969,1031),(972,1038),(971,1047)]
west3=[(971,1047),(969,1055),(970,1064)]
sw=[(970,1064),(962,1066),(961,1075),(962,1084),(966,1087),(980,1086),(996,1088),(1014,1086),(1032,1088),(1048,1086),(1054,1081),(1055,1068),(1054,1050),(1056,1032),(1054,1016),(1055,1005),(1051,1001),(1047,1000)]
wayE=[(1047,1000),(1045,990),(1044,985),(1045,977),(1044,968),(1045,959)]
north=[(1045,959),(1052,960),(1068,958),(1082,960),(1087,955),(1088,940),(1086,925),(1088,908),(1086,899),(1078,896),(1060,897),(1042,895),(1030,896),(1025,901),(1026,911),(1025,919)]
rimW=[(1025,919),(1031,922),(1032,937),(1034,955)]
pond=[(969,1031),(977,1032),(985,1031),(988,1035),(989,1040),(988,1045),(983,1050),(976,1051),(971,1047)]
def cat(*s):
    o=[]
    for q in s:
        for p in q:
            if not o or o[-1]!=p:o.append(p)
    return o[:-1] if o[0]==o[-1] else o
floor=cat(wayW,top,west1,pond,west3,sw,wayE,north,rimW)
W=[('wall-t909db',wayW),('wall-1',top),('wall-tc099a',cat(west1,west2,west3)),('wall-2',sw),('wall-tdacd8',wayE),('wall-3',north),('wall-t78517',rimW),
('ledge-t59fa1',[(1036,991),(1034,997),(1030,999),(1016,1001)]),
('ledge-t49f0b',[(1047,1000),(1048,1014),(1049,1022),(1048,1034)]),
('ledge-1',[(1015,1047),(1025,1048),(1036,1046)]),
('ledge-td77fc',[(1045,959),(1047,954),(1054,952),(1067,950)]),
('ledge-t280e8',[(1080,938),(1081,925),(1086,921)]),
('ledge-t690cc',[(969,1031),(977,1032),(985,1031)]),
('ledge-t38051',[(971,1047),(976,1051),(983,1050)]),
('ledge-2',[(970,1064),(972,1071),(970,1078)])]
names={'sharug-isle':'Sharug Isle','dvucca-isle':'Dvucca Isle','east-shore':'East shore','islets-north':'Northern islets','islets-west':'Western islets'}
s=open('drawing.svg').read(); head=s[:s.rindex('</svg>')].rstrip()
o=[head]
for a,n in names.items():
    o.append(f'<g id="{a}" data-name="{n}">')
    if a=='sharug-isle':
        o.append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{d(floor,1)}"/>')
        o+= [f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(p)}"/>' for i,p in W]
    o+=[f'<path id="wall-{101+list(c).index(k)}" class="rm-s-wall" data-layer="walls" d="{d(p,z)}"/>' for k,(ar,z,p) in c.items() if ar==a]
    o.append('</g>')
open('out/drawing.svg','w').write('\n'.join(o)+'\n</svg>\n')
