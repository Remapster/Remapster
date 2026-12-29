import json,subprocess,math
def samp(p,n):
    L=[0]
    for a,b in zip(p,p[1:]): L.append(L[-1]+math.dist(a,b))
    r=[]
    for i in range(n):
        t=L[-1]*i/(n-1)
        for k in range(len(p)-1):
            if t<=L[k+1]+1e-9:
                f=(t-L[k])/(L[k+1]-L[k]);r.append((p[k][0]+f*(p[k+1][0]-p[k][0]),p[k][1]+f*(p[k+1][1]-p[k][1])));break
    return r
# area, id, outer wall run, inner wall run (points on the drawn walls)
B=[('north-ring','nw',[(856,884),(856,873),(866,863),(885,856)],[(872,887),(876,878),(886,874)]),
('north-ring','n',[(919,870),(932,863),(936,844),(936,838)],[(905,856),(915,853),(917,844),(918,838)]),
('north-ring','nn',[(920,816),(921,809),(930,799),(952,792)],[(936,822),(942,814),(952,808)]),
('north-ring','ne',[(1100,857),(1109,858),(1124,865),(1127,884)],[(1096,872),(1107,876),(1110,886)]),
('west-hall','w',[(921,1096),(921,1100),(924,1120),(938,1126)],[(938,1095),(938,1099),(945,1109)]),
('south-way','sw',[(985,1228),(986,1237),(992,1252),(1008,1255)],[(1000,1224),(1003,1234),(1012,1237)]),
('south-way','s',[(1035,1257),(1046,1254),(1060,1246),(1062,1235)],[(1035,1240),(1042,1236),(1046,1227)]),
('south-way','se',[(1047,1207),(1051,1192),(1060,1181),(1074,1177)],[(1064,1210),(1065,1204),(1079,1194)]),
('south-way','e',[(1105,1192),(1111,1190),(1122,1184),(1126,1168)],[(1099,1176),(1107,1173),(1110,1163)])]
for a,i,o,n in B:
    mid=[((p[0]+q[0])/2,(p[1]+q[1])/2) for p,q in zip(samp(o,20),samp(n,20))]
    L=sum(math.dist(p,q) for p,q in zip(mid,mid[1:]))
    N=round(L/5)+1
    d=' '.join(f'M{round(p[0])},{round(p[1])} L{round(q[0])},{round(q[1])}' for p,q in zip(samp(o,N),samp(n,N)))
    print(i,round(L),N)
    print(subprocess.run(['./mgpy','svgq.py','add',a,f'<path id="stairs-{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>'],capture_output=True,text=True))
