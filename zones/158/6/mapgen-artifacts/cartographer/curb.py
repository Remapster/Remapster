# curb round the shaft: line outward from the centre every 15 degrees, per turn
import subprocess,math,re
for L in ['L1','L2','L3','L4','L5','L6','L7','L8']:
    out=[]
    for a in range(0,360,15):
        x,y=[round(1024+44*f(math.radians(a))) for f in (math.cos,math.sin)]
        t=subprocess.run(['./mgpy','measure.py','line','1024','1024',str(x),str(y),'--trim',L,'--climb','0.6'],capture_output=True,text=True).stdout
        hs=[float(v) for v in re.findall(r'step at \([^)]*\): \S+ -> (\S+)',t)]
        st=re.findall(r'step at \(([\d.]+), ([\d.]+)\): (\S+) -> (\S+)',t)
        d=[(round(math.hypot(float(u)-1024,float(v)-1024)),round(float(q)-float(p),1)) for u,v,p,q in st]
        out.append((a,[i for i in d if i[0]<32]))
    print(L,out)
