import subprocess,json,collections,sys
for u,v in [(949,1016),(1035,1016),(950,1096),(1035,1096),(992,1056)]:
    t=subprocess.run(["./mgpy","measure.py","grid",*map(str,(u-12,v-12,u+12,v+12)),"--step","1"],capture_output=True,text=True).stdout
    rows=[l.replace('|',' ').split() for l in t.splitlines()]
    P={}
    for r in rows:
        try: n=[float(x) if x!='-' else None for x in r]
        except ValueError:
            continue
        if len(n)==26:
            us=range(u-12,u+13)
            for a,h in zip(us,n[1:]): P[(a,n[0])]=h
    if not P: print(t[:1500]); sys.exit()
    m=P[(u,v)]
    S=[k for k,h in P.items() if h is not None and abs(h-m)<.1]
    xs=[k[0] for k in S];ys=[k[1] for k in S]
    print((u,v),m,len(S),"mean",sum(xs)/len(S),sum(ys)/len(S),"box",min(xs),max(xs),min(ys),max(ys))
