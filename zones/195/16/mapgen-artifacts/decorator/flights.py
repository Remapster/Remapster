import subprocess,sys,re,json
# corridor centre lines, along one axis
R={'nw1':(410,480,552,480),'nw2':(416,474,416,614),'nw4':(410,608,462,608),'nw5':(480,538,480,590),'nw6':(474,544,530,544),
'w1':(224,1140,224,1190),'w2':(218,1184,360,1184),'sw1':(736,1050,736,1192),'sw2':(730,1056,775,1056),
'e4a':(920,928,1062,928),'e4b':(1056,870,1056,934),'e8a':(1312,1048,1312,1125),'e8b':(1242,1120,1316,1120),'e8c':(1248,1114,1248,1160),
'e6a':(1652,864,1702,864),'e6b':(1696,858,1696,916),'e6d':(1712,928,1766,928),'e6e':(1760,792,1760,934),
'l1':(1520,1312,1622,1312),'l2':(1640,1310,1688,1310),'l3':(1704,1310,1752,1310),'l4':(1696,1264,1696,1300),'l5':(1696,1322,1696,1360)}
out={}
for k,(a,b,c,d) in R.items():
    ax=0 if b==d else 1
    lo,hi=((a,c),(b,d))[ax]
    s=[]
    for t in range(lo,hi,20):
        e=min(t+20,hi)
        p=(t,b,e,b) if ax==0 else (a,t,a,e)
        o=subprocess.run([sys.executable,'measure.py','profile',*map(str,p)],capture_output=True,text=True).stdout
        s+=[(float(m[ax]),float(m[2])) for m in re.findall(r'^\s*([\d.]+)\s+([\d.]+)\s+[\d.]+\s+(-?[\d.]+)\s*$',o,re.M)]
    s=sorted(set(s))
    # drop ribs: samples far above both neighbours' lower values
    c2=[p for i,p in enumerate(s) if p[1]-min(q[1] for q in s[max(0,i-3):i+4])<2.2]
    runs=[];st=None;last=None
    for (x0,h0),(x1,h1) in zip(c2,c2[1:]):
        if abs(h1-h0)>.15:
            if st is None or x0-last>3.4:
                if st is not None: runs.append((st,last,hs,hl))
                st=(x0+x1)/2;hs=h0
            last=(x0+x1)/2;hl=h1
    if st is not None: runs.append((st,last,hs,hl))
    print(k,[tuple(round(v,1) for v in r) for r in runs])
