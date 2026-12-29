import subprocess,re
def g(u,v):
    o=subprocess.run(['./mgpy','measure.py','at',str(u),str(v),'--trim','lower'],capture_output=True,text=True).stdout
    return o
print(g(800,950)[:300])
