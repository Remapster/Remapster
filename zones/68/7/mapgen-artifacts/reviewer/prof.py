import subprocess,re,sys
def p(n,*a):
    o=subprocess.run(['./mgpy','measure.py','profile',*map(str,a),'--n','28'],capture_output=True,text=True).stdout.splitlines()
    v=[]
    for l in o:
        t=l.split()
        try: v.append(float(t[-1]))
        except: 
            if t and t[-1]=='-': v.append(None)
    L=((a[2]-a[0])**2+(a[3]-a[1])**2)**.5/1.6/28
    m=[(abs(b-c)) for b,c in zip(v,v[2:]) if b is not None and c is not None]
    print(n,a,'sample %.2f yalm'%L,' '.join('-' if x is None else '%.1f'%x for x in v))
for y in range(1010,1046,3): p('shelf',1050,y,1072,y)
p('bank',1342,832,1320,832); p('bank',1311,862,1311,840); p('bank',1350,832,1372,832)
