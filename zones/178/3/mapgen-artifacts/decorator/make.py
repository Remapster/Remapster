import re
s=open('out/decor.svg').read()
W={'north-halls':[('nw','M811,921 L816,925 L853,953 L853,966 L838,981 L825,981 L797,944 L793,939 A14,14 0 0 1 811,921 Z'),('ne','M1237,871 L1232,867 L1195,839 L1195,826 L1210,811 L1223,811 L1251,848 L1255,853 A14,14 0 0 1 1237,871 Z')],
'south-halls':[('sw','M811,1127 L816,1123 L853,1095 L853,1082 L838,1067 L825,1067 L797,1104 L793,1109 A14,14 0 0 0 811,1127 Z'),('se','M1237,1177 L1232,1181 L1195,1209 L1195,1222 L1210,1237 L1223,1237 L1251,1200 L1255,1195 A14,14 0 0 0 1237,1177 Z')]}
T={'nw':((774,625),(783,634),-1,1),'ne':((1274,625),(1265,634),1,1),'sw':((774,1423),(783,1414),-1,-1),'se':((1274,1423),(1265,1414),1,-1)}
for g,ws in W.items():
    b=''
    for k,d in ws: b+=f'<path id="water-channel-{k}" data-layer="water" class="rm-f-water" d="{d}"/>\n'
    for k,_ in ws:
        a,c,x,y=T[k]
        d=' '.join(f'M{a[0]+x*o},{a[1]+y*o} L{c[0]+x*o},{c[1]+y*o}' for o in (0,4,8,11))
        b+=f'<path id="stairs-warp-{k}" data-layer="stairs" class="rm-s-stair" d="{d}"/>\n'
    s=re.sub(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+b+m[2],s,flags=re.S)
open('out/decor.svg','w').write(s)
