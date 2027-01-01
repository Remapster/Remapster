# steepest and gentlest side of each rock: 8 rays from its top, from the height map
import subprocess,re
from math import cos,sin,pi
for n,(x,y) in {'I-8a':(1145,1021),'I-8b':(1172,1024),'H-9':(1022,1088),'G-10':(900,1214)}.items():
    for k in range(8):
        a=k*pi/4; X,Y=round(x+13*cos(a)),round(y+13*sin(a))
        o=subprocess.run(['./mgpy','measure.py','line',str(X),str(Y),str(x),str(y)],capture_output=True,text=True).stdout
        print(n,k*45,' | '.join(re.sub(r'\s+',' ',l.strip()) for l in o.splitlines()[1:]))
