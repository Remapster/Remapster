s=open('scratch/arcs.py').read()
s=s.replace("def arc(run,c):\n    global worst\n","""def arc(run,c,split=True):
    global worst
""").replace("    if math.dist(cc,c)>1: print(","""    if split and math.dist(cc,c)>.6:
        # go through the exact north, east, south and west points of the circle
        A=lambda p:math.atan2(p[1]-c[1],p[0]-c[0]); sg=1 if sw else -1
        t=lambda p:(sg*(A(p)-A(a)))%(2*math.pi)
        card=sorted((q for q in [(c[0]+28,c[1]),(c[0],c[1]+28),(c[0]-28,c[1]),(c[0],c[1]-28)] if .3<t(q)<abs(ang)-.3),key=t)
        if card:
            full=[a]+card+[b]; seg=[]
            for u,v in zip(full,full[1:]):
                n=[u]+[q for q in run if t(u)%(2*math.pi)+.01<t(q)<t(v)-.01]+[v]
                seg.append(arc(n,c,False))
            return ' '.join(seg)
    if math.dist(cc,c)>.9: print(""")
open('scratch/arcs.py','w').write(s)
