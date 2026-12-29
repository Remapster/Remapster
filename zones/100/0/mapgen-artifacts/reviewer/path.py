import json,subprocess,sys,re,heapq,math
# least steep way up, from measure grid at 1 px
def grid(b):
    import os
    o=subprocess.run([sys.executable,'measure.py','grid',*map(str,b),'--step','1','--json'],capture_output=True,text=True)
    return o.stdout or o.stderr
for name,b in (('N',(985,1095,1030,1142)),('E',(1090,1125,1135,1172)),('S',(1010,1288,1055,1335))):
    t=grid(b); open('scratch/g%s.json'%name,'w').write(t); print(name,len(t),t[:300])
