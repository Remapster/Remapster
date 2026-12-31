import subprocess,math,sys
def prof(a,b,c,d,n):
    o=subprocess.run(['./mgpy','measure.py','profile',*map(str,(a,b,c,d)),'--n',str(n),'--trim','L0'],capture_output=True,text=True).stdout
    return [l.split() for l in o.splitlines()[2:]]
for name,xs,y0,y1 in(('ledge-5',[1092,1093,1094,1095,1096,1096.5,1097,1097.5,1098,1098.5],941,949),('ledge-6',[1090,1092,1093,1094,1095,1095.5,1096,1096.5,1097,1097.5,1098],973,984)):
    for x in xs:
        r=prof(x,y0,x,y1,int((y1-y0)*4))
        print(name,x,' '.join('%s'%(t[3] if t[3]=='-' else '%.1f'%float(t[3])) for t in r if len(t)==4))
