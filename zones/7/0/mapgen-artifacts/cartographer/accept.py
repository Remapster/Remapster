import json,re
J=json.load(open('scratch/links.json'));old=json.load(open('scratch/joins.json')) if __import__('os').path.exists('scratch/joins.json') else []
import numpy as np
n=0
for q in J:
    p=q['pts'];h=q['h'];L=sum(np.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(p,p[1:]))*1.25;d=abs(h[0]-h[-1]);nan=q['slope']!=q['slope'];sl=q['slope']
    x,y=p[0]
    if not(1249<x<1378 and 1026<y<1181):continue
    step=d<=1.0 and L<=4 and (nan or sl<=76);ramp=d>1 and d<=L*1.0 and not nan and sl<=55
    known=min(h[0],h[-1])<-14 and max(h)<-14 and L<6 and sl<70 and (np.hypot(x-1365.9,y-1107.1)<2 or np.hypot(x-1324.9,y-1173.9)<2)
    flat=nan and d<=.8 and L<=6.5
    if step or ramp or known or flat: old.append(p);n+=1;print(p[0],p[-1],round(h[0],1),round(h[-1],1),round(L,1),sl if nan else round(sl),'known' if known else '')
json.dump(old,open('scratch/joins.json','w'));print(n,'joined')
