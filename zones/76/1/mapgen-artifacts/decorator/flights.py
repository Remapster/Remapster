import subprocess,json
F=[("north",1024,768,'v'),("west",768,960,'v'),("east",1280,960,'v'),("west",896,960,'h'),("east",1152,960,'h'),("west",832,1088,'v'),("west",896,1088,'v'),("east",1152,1088,'v'),("east",1216,1088,'v'),("west",832,1152,'v'),("east",1216,1152,'v'),("centre",1024,1216,'v')]
for a,x,y,d in F:
    L=[x,y-20,x,y+20] if d=='v' else [x-20,y,x+20,y]
    o=subprocess.run(["./mgpy","measure.py","profile",*map(str,L),"--n","80"],capture_output=True,text=True).stdout
    r=[l.split() for l in o.splitlines() if l[:3]=='  '+l[2:3] and l.strip()[:1].isdigit()]
    k=1 if d=='v' else 0
    h=[(float(q[k]),float(q[3])) for q in r if q[3]!='-']
    ch=[h[i][0] for i in range(1,len(h)) if abs(h[i][1]-h[i-1][1])>.08]
    print(a,x,y,d,h[0][1],h[-1][1],ch[0],ch[-1],len(ch))
