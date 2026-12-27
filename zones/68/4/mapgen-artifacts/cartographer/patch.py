s=open('scratch/build.py').read()
s=s.replace("(1065,1060),(1089,1057)","(1065,1060),(1072,1059),(1089,1057)")
s=s.replace("d=lambda p,z","""U=[(1072,1059),(1070,1054),(1065,1050),(1056,1050),(1052,1054),(1051,1059),(1054,1066)]
def oct(x0,y0,x1,y1,k=3):
    return [(x0+k,y0),(x1-k,y0),(x1,y0+k),(x1,y1-k),(x1-k,y1),(x0+k,y1),(x0,y1-k),(x0,y0+k)]
P=[oct(1005,1011,1015,1021),oct(1077,1001,1085,1009,2),oct(1096,1020,1106,1030),oct(1021,1059,1029,1067,2),oct(1034,1092,1043,1101)]
area=lambda p:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
hole=lambda p:p[::-1] if area(p)*area(N+S+E)>0 else p
d=lambda p,z""",1)
s=s.replace("""d="{d(N+S+E,' Z')}"/>""","""d="{' '.join([d(N+S+E,' Z')]+[d(hole(p),' Z') for p in P])}"/>""")
s=s.replace("""d="{d(L)}"/>
""","""d="{d(L)}"/>
<path id="ledge-2" class="rm-s-wall" data-layer="walls" d="{d(U)}"/>
{chr(10).join('<path id="wall-%d" class="rm-s-wall" data-layer="walls" d="%s"/>'%(i+1,d(p,' Z')) for i,p in enumerate(P))}
""")
open('scratch/build.py','w').write(s)
