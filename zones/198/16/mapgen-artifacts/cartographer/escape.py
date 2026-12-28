import json,subprocess,heapq,math,sys
B={'1012,564':(1000,552,1024,576),'1036,564':(1024,552,1048,576),'948,628':(936,616,960,640),'948,652':(936,640,960,664),'948,1164':(936,1152,960,1176),'1420,1012':(1408,1000,1432,1024),'tunnel 729,931':(716,916,740,944),'tunnel 1305,995':(1292,980,1316,1008)}
for n,b in B.items():
    t=subprocess.run(['./mgpy','measure.py','grid',*map(str,b),'--step','1'],capture_output=True,text=True).stdout.splitlines()
    H={}
    xs=None
    for l in t:
        f=l.split()
        if 'u' in f and 'v' in f: xs=[int(float(q)) for q in f[3:]]; continue
        if xs and len(f)==len(xs)+1:
            for x,q in zip(xs,f[1:]):
                if q!='-': H[x,int(float(f[0]))]=float(q)
    s=min(H,key=H.get)
    D={s:(0)};prev={};Q=[(0,s)];done=set();end=None
    while Q:
        d,p=heapq.heappop(Q)
        if p in done: continue
        done.add(p)
        if H[p]>=-20.6: end=p;break
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                q=(p[0]+dx,p[1]+dy)
                if q in H and q not in done:
                    sl=math.degrees(math.atan2(max(0,H[q]-H[p]),math.hypot(dx,dy)/1.6))
                    m=max(d,sl)
                    if m<D.get(q,999): D[q]=m;prev[q]=p;heapq.heappush(Q,(m,q))
    path=[end]
    while path[-1]!=s: path.append(prev[path[-1]])
    print(n,'bottom',s,H[s],'steepest part of the easiest way out: %.0f deg'%d,[(p,H[p]) for p in path[::-1]])
