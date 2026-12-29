import subprocess,json,heapq,math
def load(b):
    o=subprocess.run(['./mgpy','measure.py','grid',*map(str,b),'--trim','ground','--step','1','--json'],capture_output=True,text=True).stdout
    return json.loads(o)
def run(name,b,s,t):
    d=load(b)
    H=d.get('h') or d.get('heights') or [v for k,v in d.items() if isinstance(v,(dict,list)) and k not in('box','u','v')][0]
    if isinstance(H,dict): H=list(H.values())[0]
    st=d['step']; w=len(d['u'])
    k=max(1,round(3/st)) # slope over ~3 px baseline (1.9 yalm)
    def idx(p): return (int((p[1]-b[1])/st),int((p[0]-b[0])/st))
    S,T=idx(s),idx(t); best={S:0};q=[(0,S)]
    while q:
        c,(i,j)=heapq.heappop(q)
        if (i,j)==T: break
        if c>best[(i,j)]: continue
        for di in(-1,0,1):
            for dj in(-1,0,1):
                n=(i+di,j+dj)
                if n==(i,j) or not(0<=n[0]<len(H) and 0<=n[1]<w) or H[n[0]][n[1]] is None or H[i][j] is None: continue
                sl=abs(H[n[0]][n[1]]-H[i][j])/(math.hypot(di,dj)*st/1.6)
                c2=max(c,math.degrees(math.atan(sl)))
                if c2<best.get(n,99): best[n]=c2; heapq.heappush(q,(c2,n))
    print(name,'step',st,H[S[0]][S[1]],H[T[0]][T[1]],'min over paths of steepest slope',round(best.get(T,999),1))
run('mound N',(1064,1018,1108,1052),(1066,1022),(1090,1036))
run('mound S',(1064,1060,1108,1094),(1066,1090),(1090,1074))
run('ledge N',(1066,996,1110,1020),(1068,1018),(1090,1003))
run('ledge S',(1066,1096,1110,1116),(1068,1098),(1090,1109))
run('nw bank',(992,997,1030,1012),(1024,1008),(1000,1008))
run('nw bank to deck',(992,997,1030,1022),(1024,1008),(1000,1018))
print('gradient of the flanks')
d=load((1064,1018,1108,1054)); 
H=[v for k,v in d.items() if isinstance(v,(dict,list)) and k not in('box','u','v')][0]
if isinstance(H,dict): H=list(H.values())[0]
for i in range(2,len(H)-2):
    r=''
    for j in range(2,len(d['u'])-2):
        try:
            gx=(H[i][j+1]-H[i][j-1]); gy=(H[i+1][j]-H[i-1][j]); g=math.degrees(math.atan(math.hypot(gx,gy)/2*1.6)); r+='#' if g>55 else '+' if g>45 else '-' if g>30 else ' '
        except TypeError: r+='?'
    print(r)
