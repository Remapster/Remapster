import subprocess
for name,y0,y1,x0,x1 in [('h10 ledges',1204,1236,1030,1066),('f7 ledges',908,938,790,824),('se tip',872,898,1284,1312)]:
    print(name); print(subprocess.run(['./mgpy','measure.py','grid',str(x0),str(y0),str(x1),str(y1),'--trim','plateau'],capture_output=True,text=True).stdout[:2500])
