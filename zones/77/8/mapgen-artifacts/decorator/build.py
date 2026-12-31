import re
A={k:[] for k in "great-hall lower-west dais middle-corridor north-hall south-hall north-corridor south-corridor east-hall".split()}
def col(a,i,x,y,r,s='building',x2=''): A[a].append(f'<circle id="{i}" data-layer="landmarks" class="rm-f-paper rm-s-{s}"{x2} cx="{x}" cy="{y}" r="{r}"/>')
def path(a,i,c,d,l='landmarks'): A[a].append(f'<path id="{i}" data-layer="{l}" class="{c}" d="{d}"/>')
def big(a,n,x,y,ramp):
    p=lambda *q:' '.join(f'{"M" if k==0 else "L"}{x+u},{y+v}' for k,(u,v) in enumerate(q))+' Z'
    e=41; o=23; m=32; w=16
    pts=[(-o,-e),(o,-e),(o,-m),(m,-m),(m,-w),(e,-w),(e,w),(m,w),(m,m),(o,m),(o,e),(-o,e),(-o,m),(-m,m),(-m,w),(-e,w),(-e,-w),(-m,-w),(-m,-m),(-o,-m)]
    path(a,n+'-plate','rm-s-decoration',p(*pts))
    path(a,n+'-ramp','rm-s-decoration', f'M{x+e},{y-w} H{x+52} V{y+w} H{x+e}' if ramp=='e' else f'M{x-w},{y-e} V{y-51} H{x+w} V{y-e}')
    col(a,n+'-disc',x,y,25)
    for k,(u,v) in enumerate([(-m,-m),(m,-m),(m,m),(-m,m)],1): col(a,f'{n}-post-{k}',x+u,y+v,9)
def small(a,n,x,y):
    path(a,n+'-plate','rm-s-decoration',f'M{x-39},{y-39} H{x+39} V{y+39} H{x-39} Z')
    col(a,n+'-disc',x,y,25)
    for k,(u,v) in enumerate([(-29,-29),(29,-29),(29,29),(-29,29)],1): col(a,f'{n}-post-{k}',x+u,y+v,4,'decoration')
small('great-hall','disc-ne',782,854); big('great-hall','disc-sw',782,1193,'n')
big('north-hall','disc-north',1208,768,'e'); big('south-hall','disc-south',1208,1280,'e')
small('east-hall','disc-east',1464,1024)
for k,(x,y) in enumerate([(824,799),(923,896),(923,995),(923,1053),(923,1152),(824,1249)],1): col('great-hall',f'column-hall-{k}',x,y,7)
for k,(x,y) in enumerate([(981,995),(1039,995),(981,1053),(1039,1053)],1): col('great-hall',f'column-west-corridor-{k}',x,y,5,'decoration')
for k,(x,y) in enumerate([(1150,995),(1266,995),(1150,1053),(1266,1053)],1): col('middle-corridor',f'column-middle-{k}',x,y,5,'decoration')
P=[(1406,739),(1406,797),(1435,825),(1493,825)]
for k,(x,y) in enumerate(P,1):
    col('north-corridor',f'column-north-{k}',x,y,5,'decoration'); col('south-corridor',f'column-south-{k}',x,2048-y,5,'decoration')
for k,(x,y) in enumerate([(1406,966),(1522,966),(1406,1082),(1522,1082)],1): col('east-hall',f'column-east-{k}',x,y,9)
for k,y in enumerate([928,1120],1): col('lower-west',f'column-lower-{k}',697,y,9,x2=' data-unreached="1"')
for k,(x,y) in enumerate([(573,976),(671,976),(671,1072),(573,1072)],1): col('dais',f'column-dais-{k}',x,y,6)
A['dais'].append('<rect id="dais-upright" data-layer="landmarks" class="rm-f-paper rm-s-building" x="617" y="1010" width="9" height="26"/>')
for k,x in enumerate(range(1167,1252,6),1): path('middle-corridor',f'stair-{k}','rm-s-stair',f'M{x},1002 V1046','stairs')
s=open('decor.svg').read()
for a,v in A.items():
    s,n=re.subn(rf'(<g id="{a}"[^>]*>\n)</g>',lambda m:m[1]+'\n'.join(v)+'\n</g>',s); assert n==1,a
open('out/decor.svg','w').write(s)
