import subprocess,re
def prof(a,b):
    o=subprocess.run(['./mgpy','measure.py','profile',*map(str,a+b),'--trim','lower','--help'],capture_output=True,text=True).stdout
    return o
print(prof((1025,985),(1025,1008)))
