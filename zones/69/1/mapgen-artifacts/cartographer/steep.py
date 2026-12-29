import re,subprocess,sys
def prof(a,b,c,d):
    o=subprocess.run(['./mgpy','measure.py','line',*map(str,(a,b,c,d)),'--trim','lower','--climb','0.05','--json'],capture_output=True,text=True).stdout
    return o
print(prof(975,1185,994,1185)[:600])
