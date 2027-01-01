import re
import xml.etree.ElementTree as ET
P={'q3':(1088,880),'q4':(1017,1063),'q5':(1440,1370),'q0':(698,750),'q1':(725,845),'q2':(769,757)}
t=ET.parse('drawing.svg')
for k,(x,y) in P.items():
    print('==',k,x,y)
    for e in t.iter():
        d=e.get('d')
        if not d or 'wall' not in (e.get('data-layer') or ''): continue
        n=[tuple(map(float,m)) for m in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',d)]
        near=[q for q in n if abs(q[0]-x)<22 and abs(q[1]-y)<22]
        if near: print(e.get('id'),e.get('data-layer'),e.get('class'),'ends',n[0],n[-1],'near',near)
