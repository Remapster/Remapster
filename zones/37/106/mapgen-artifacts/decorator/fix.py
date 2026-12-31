import re
p='out/decor.svg'; s=open(p).read()
NWP=[(839,1210),(833,1207),(824,1208),(828,1216),(833,1220)]
NWA=[(828,1207),(821,1203),(818,1208),(825,1212)]
SP=[(858,1263),(859,1270),(864,1277),(869,1270),(870,1263)]
SA=[(861,1274),(861,1286),(867,1286),(867,1274)]
m=lambda q:[(1728-x,y) for x,y in q]
for side,dx in (('west',0),('east',320)):
    for k,q in (('post-nw',NWP),('post-ne',m(NWP)),('post-s',SP),('arm-nw',NWA),('arm-ne',m(NWA)),('arm-s',SA)):
        d='M'+' L'.join(f'{x+dx},{y}' for x,y in q)+' Z'
        s,n=re.subn(rf'(<path id="{side}-{k}"[^>]*? d=")[^"]*',lambda a:a.group(1)+d,s); assert n==1,(side,k)
open(p,'w').write(s)
