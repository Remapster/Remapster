import subprocess,json,re
def prof(a,b,c,d,n):
    o=subprocess.run(['./mgpy','measure.py','profile',*map(str,(a,b,c,d)),'--trim','lower','--n',str(n),'--json'],capture_output=True,text=True)
    return o.stdout
print(prof(918,895,932,895,28)[:3000])
