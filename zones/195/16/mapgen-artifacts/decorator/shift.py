import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('scratch/run3.py').read())
for i,k,x,y,r,K in cur[:5]:
    for s in (0,2,3,4,5,6):
        for o in (-1,0,1):
            a=math.radians(r);X1=x+s*math.cos(a)-o*math.sin(a);Y1=y+s*math.sin(a)+o*math.cos(a)
            X1,Y1=round(X1,1),round(Y1,1)
            print(i,s,o,X1,Y1,ev(k,X1,Y1,r,K),head(k,X1,Y1,r,K))
for q in ((6,'ledge-13',1564.6,928,-5,.3),(6,'ledge-13',1565,927.8,-4,.3),(7,'ledge-14',1698.4,992,176,.3),(7,'ledge-14',1698,992.2,176,.3)): print(q,ev(*q[1:]),head(*q[1:]))
