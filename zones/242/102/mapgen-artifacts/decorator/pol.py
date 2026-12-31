import math,subprocess
def run(trim,r,a0,a1,s):
    P=[];A=[]
    a=a0
    while a<=a1:
        t=math.radians(a);P+=["%.1f"%(1024+r*math.sin(t)),"%.1f"%(1228-r*math.cos(t))];A.append(a);a+=s
    o=subprocess.run(["./mgpy","measure.py","at",*P,"--trim",trim],capture_output=True,text=True).stdout.strip().split("\n")
    print(trim,r);print("\n".join("%.1f %s"%(a,l) for a,l in zip(A,o[-len(A):])))
run("hall",400,30,90,2)
run("hall",400,305,334,1)
run("hall",400,135,172,3)
run("hall",400,185,305,8)
run("hall",330,20,60,8)
