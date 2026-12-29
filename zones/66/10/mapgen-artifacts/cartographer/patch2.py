s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("def insert(p):","def insert(p,near=2):"); r("if Point(v).distance(q)<=2: return v","if Point(v).distance(q)<=near: return v")
r("if abs(al-g)>1 or abs(ac-inn)>4: continue","if abs(al-g)>3 or abs(ac-inn)>4: continue")
r("        w=insert(pt(g,out+4*away)); \n        ledges[a].append([pt(g,out),w])","""        w=insert(pt(g,out+3*away),.9)
        if Point(w).distance(Point(pt(g,out)))>=2.5: ledges[a].append([pt(g,out),w])
        if not any(pt(g,inn) in (l[0],l[-1]) for l in ledges[a]): print('OPEN',L['ref'],pt(g,inn))""")
open('scratch/build.py','w').write(s)
