import re,math
P='scratch/draw.py'; s=open(P).read()
s=s.replace('L793,1053 L789,1056 L792,1060','L793,1053 L792,1060').replace('L808,1053 L812,1056 L808,1060','L808,1053 L808,1060')
s=s.replace('M789,1056 L780,1055 L773,1058 M812,1056 L821,1057 L828,1054','M792,1056 L783,1055 L775,1058 M808,1056 L818,1057 L826,1054')
s=re.sub(r'(id="bone-splinters".*? d=")[^"]*',r'\1M783,1037 L788,1035 L792,1043 L787,1044Z M794,1027 L800,1024 L802,1031 L796,1033Z M787,1071 L796,1068 L799,1073 L790,1076Z M811,1081 L817,1078 L820,1085 L814,1087Z M822,1034 L829,1032 L831,1038 L825,1040Z',s)
s=s.replace('id="pond-rocks" data-layer="decorations" class="rm-f-paper rm-s-decoration"','id="pond-rocks" data-layer="decorations" class="rm-f-rock"')
def rnd(pts,r=3):
    o=f'M{pts[0][0]},{pts[0][1]}'
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        def t(p):
            d=math.dist(p,b);k=min(r,d/2)/d
            return f'{b[0]+(p[0]-b[0])*k:.0f},{b[1]+(p[1]-b[1])*k:.0f}'
        o+=f' L{t(a)} Q{b[0]},{b[1]} {t(c)}'
    return o+f' L{pts[-1][0]},{pts[-1][1]}'
A=[(1208,800),(1206,810),(1200,815),(1195,826),(1195,838),(1204,846),(1205,852),(1208,857),(1211,865)]
B=[(1224,800),(1226,810),(1233,816),(1237,827),(1238,836),(1228,842),(1227,849),(1220,854),(1219,866)]
s=re.sub(r'(id="pond-edge".*? d=")[^"]*',lambda m:m[1]+rnd(A)+' '+rnd(B),s)
open(P,'w').write(s)
