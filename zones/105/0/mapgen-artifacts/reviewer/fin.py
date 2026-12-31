import json,re,subprocess,sys
t=subprocess.run([sys.executable,'measure.py','drops','0','0','2048','2048','--trim','all','--drawing'],capture_output=True,text=True)
o=t.stdout or t.stderr
M=[(544,832),(720,688),(800,832),(672,992),(912,848),(928,928),(896,1024),(992,960),(1024,1024),(1056,992),(1072,720),(1136,848),(1152,1120),(1248,992),(1200,1264)]
n=0
for l in o.splitlines():
    m=re.search(r'([\d.]+) yalm down.*?\((\d+), (\d+)\)',l)
    if m:
        n+=1;x,y=int(m[2]),int(m[3])
        if min(abs(x-a)+abs(y-b) for a,b in M)>60: print(l.strip())
print(n, o[:200] if not n else '')
