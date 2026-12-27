import json,subprocess,heapq
def grid(b):
    o=subprocess.run(['./mgpy','measure.py','grid',*map(str,b),'--step','1','--json'],capture_output=True,text=True).stdout
    return json.loads(o)
places={'A 928,971':((920,960,936,982),'v'),'B 968,992':((958,984,978,1000),'h'),'C 992,907':((984,898,1000,918),'v'),'D 972,1056':((962,1048,982,1064),'h'),'E 1147,992':((1138,985,1156,1000),'h'),'control tunnel 960,928':((950,918,970,938),'h'),'control 1120,1056 tunnel 1040':((1030,1046,1050,1066),'h')}
first=1
for n,(b,d) in places.items():
    g=grid(b)
    if first: print(str(g)[:300]); first=0
    t=g['tables'] if 'tables' in g else g
    # find rows
    def find(x):
        if isinstance(x,list) and x and isinstance(x[0],list): return x
        if isinstance(x,dict):
            for v in x.values():
                r=find(v)
                if r: return r
        if isinstance(x,list):
            for v in x:
                r=find(v)
                if r: return r
    R=find(g)
    H,W=len(R),len(R[0])
    val=lambda r,c:R[r][c] if isinstance(R[r][c],(int,float)) else None
    start=[(r,0) for r in range(H)] if d=='h' else [(0,c) for c in range(W)]
    goal=(lambda r,c:c==W-1) if d=='h' else (lambda r,c:r==H-1)
    q=[(0,r,c) for r,c in start if val(r,c) is not None and val(r,c)<1]; best={}
    while q:
        m,r,c=heapq.heappop(q)
        if (r,c) in best: continue
        best[r,c]=m
        if goal(r,c) and val(r,c)<1: print(n,'smallest possible largest step (yalm):',round(m,2)); break
        for dr in(-1,0,1):
            for dc in(-1,0,1):
                a,e=r+dr,c+dc
                if 0<=a<H and 0<=e<W and val(a,e) is not None and (a,e) not in best:
                    heapq.heappush(q,(max(m,abs(val(a,e)-val(r,c))),a,e))
    else: print(n,'no way')
