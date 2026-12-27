import subprocess,json,math,sys
def run(cx,cy,a0,a1,r,trim,step=0.5):
    pts=[];A=[]
    a=a0
    while a<=a1+1e-6:
        t=math.radians(a);pts+=[f"{cx+r*math.cos(t):.2f}",f"{cy+r*math.sin(t):.2f}"];A.append(a);a+=step
    o=subprocess.run(['./mgpy','measure.py','at',*pts,'--trim',trim],capture_output=True,text=True)
    H=[l.split()[-1] for l in o.stdout.splitlines()]
    H=[h for h in H if h.replace('.','').replace('-','').isdigit() or h=='-']
    print(cx,cy,'r',r,len(A),len(H));
    prev=None;n=0;out=[]
    for h in H:
        if h==prev:n+=1
        else:
            if prev: out.append(f"{prev}x{n*step:g}")
            prev=h;n=1
    out.append(f"{prev}x{n*step:g}");print(' '.join(out))
for r in (30,48): 
    run(1216,832,270,360,r,'upper')
    run(832,1216,180,270,r,'hall')
    run(1216,1216,0,90,r,'hall')
