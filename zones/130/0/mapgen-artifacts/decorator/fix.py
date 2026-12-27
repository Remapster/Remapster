import re
s=open('scratch/draw.py').read()
s=s.replace("a=math.radians(36);x,y=p[0]-C[0],p[1]-C[1]\n    return (C[0]+x*math.cos(a)+y*math.sin(a),C[1]+x*math.sin(a)-y*math.cos(a))",
"a=math.radians(36);x,y=p[0]-C[0],p[1]-CY\n    return (C[0]+x*math.cos(a)+y*math.sin(a),CY+x*math.sin(a)-y*math.cos(a))").replace("C=(1024,990.5)","C=(1024,990.5);CY=991.4")
s=re.sub(r"\n    add\(g,f'<path id=\"tower-\{n\}-fill.*","",s)
s=re.sub(r"\nout\['room-524'\]\.insert.*","",s)
s=re.sub(r"\nadd\('ring','<path id=\"dome-fill.*","",s)
s=s.replace("((1316.5,y),(1326,y))","((1315.6,y),(1326,y))")
open('scratch/draw.py','w').write(s)
