from subprocess import run
for l in ["1048 1121 1062 1112","923 677 937 667","1106 1181 1116 1178","1298 1059 1309 1063","1373 1050 1384 1061","1048 750 1055 738","1050 1310 1062 1310"]:
    a=list(map(float,l.split())); print('==',l)
    pts=[]
    for i in range(15):
        t=i/14; pts+=[str(round(a[0]+(a[2]-a[0])*t,1)),str(round(a[1]+(a[3]-a[1])*t,1))]
    o=run(['./mgpy','measure.py','at']+pts,capture_output=True,text=True); print((o.stdout+o.stderr)[-900:])
