# footprint of each pillar: cells with no floor height, or over 1.2 yalm above the floor round it
import subprocess,math,statistics,json
P={'p01':(1161,895),'p02':(1189,1031),'p03':(1143,1059),'p04':(1166,1070),'p05':(1102,1079),'p06':(1126,1089),'p07':(1339,1025),'p08':(1308,1116),'p09':(1371,1025),'p10':(1406,1032),
'q1':(1141,891),'q2':(1202,1013),'q3':(1147,1093),'q4':(1151,1034),'q5':(1220,1026),'q6':(1394,1012),'q7':(1358,1038)}
S=.5
for n,(x,y) in P.items():
    t=json.loads(subprocess.run(['./mgpy','measure.py','grid',*map(str,(x-11,y-11,x+11,y+11)),'--step',str(S),'--json'],capture_output=True,text=True).stdout)
    if n=='p01': print(str(t)[:300])
    g=t if isinstance(t,dict) else t[0]
    def find(d):
        if isinstance(d,list) and d and isinstance(d[0],list): return d
        for v in (d.values() if isinstance(d,dict) else d if isinstance(d,list) else []):
            r=find(v)
            if r: return r
    R=find(t)
    N=len(R); st=22/(N-1)
    fl=statistics.median([h for r in R for h in r if h is not None])
    solid={(i,j) for j in range(N) for i in range(N) if R[j][i] is None or R[j][i]>fl+1.2}
    s=min(solid,key=lambda c:math.dist(c,((N-1)/2,)*2)); comp={s};Q=[s]
    while Q:
        a,b=Q.pop()
        for c in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
            if c in solid and c not in comp: comp.add(c);Q.append(c)
    X=[x-11+a*st for a,b in comp];Y=[y-11+b*st for a,b in comp]
    top=max(R[b][a] for a,b in comp if R[b][a] is not None) if any(R[b][a] is not None for a,b in comp) else None
    print(n,(x,y),'step',st,'floor',round(fl,1),'top',top,'box %.1f-%.1f %.1f-%.1f = %.1f x %.1f'%(min(X),max(X),min(Y),max(Y),max(X)-min(X)+st,max(Y)-min(Y)+st),'eq.diam %.1f'%(2*math.sqrt(len(comp)*st*st/math.pi)))
    print('\n'.join(''.join('#' if (i,j) in comp else '.' for i in range(0,N,2 if st<.9 else 1)) for j in range(0,N,2 if st<.9 else 1)))
