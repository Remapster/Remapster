# fall from the shelf top along straight lines square to the ledge: gentlest 1.5-yalm stretch
import subprocess,math,re
def prof(a,b,n=20):
    t=subprocess.run(['./mgpy','measure.py','profile',*map(str,(*a,*b)),'--n',str(n)],capture_output=True,text=True).stdout
    return [float(m[4]) for m in re.finditer(r'^\s*([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+(-?[\d.]+)\s*$',t,re.M)]
def rot(p,k):
    x,y=p[0]-992,p[1]-992
    for _ in range(k): x,y=-y,x
    return (992+x,992+y)
for k,name in enumerate(('north','east','south','west')):
    for x in (984,987,990,992,993,994,995):
        for dx,dy in ((0,1),(.7,.7)):
            a=(x,923); L=8
            h=prof(rot(a,k),rot((x+dx*L,923+dy*L),k),32)
            step=L/32/1.6; w=5  # w steps = 0.78 yalm
            s=max((h[i]-h[i+w])/(w*step) for i in range(len(h)-w))
            print(name,x,(dx,dy),'top',h[0],'end',h[-1],'steepest',round(math.degrees(math.atan(s))))
