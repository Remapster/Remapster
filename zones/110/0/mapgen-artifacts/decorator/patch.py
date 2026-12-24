s=open('scratch/build.py').read()
s=s.replace(".buffer(3,cap_style=1)",".buffer(4,cap_style=1)")
s=s.replace("(H,1152,942)","(H,1136,934)").replace("(H,1310,1188)","(H,1316,1186),(H,1050,1096),(H,1420,1040)").replace("(H,948,819)","(H,945,819)").replace("(H,936,850)","(H,932,848)")
a=s.index("for i,(x,y) in enumerate(T,1):");b=s.index("# shells, from")
s=s[:a]+'''done=[]
for i,(x0,y0) in enumerate(T,1):
    y0+=17;s=random.choice([.92,.95,1,1.05,1.08]);best=None
    for dx in range(-30,31,2):
        for dy in range(-30,31,2):
            x,y=x0+dx,y0+dy;b=Polygon([(x-16*s,y-10*s),(x-8*s,y-34*s),(x,y-54*s),(x+8*s,y-34*s),(x+16*s,y-10*s),(x,y)])
            if min(l.distance(b) for l in RL)<9 or min(l.distance(b) for _,l in W)<4: continue
            if any(abs(x-u)<34 and abs(y-v)<44 for u,v in done): continue
            c=dx*dx+dy*dy
            if best is None or c<best[0]: best=(c,x,y)
    if best is None: print('no place for tree',i,x0,y0); continue
    _,x,y=best;done.append((x,y))
    if best[0]>200: print('tree',i,(x0,y0),'->',(x,y))
    stencil('fields','decorations',f'cypress-{i}','conifer',x,y,s,random.random()<.5)
'''+s[b:]
s=s.replace('''    q=[(round(1320+x/3),round(770+y/3)) for x,y in p]
''','''    q=[(1320+x/3,770+y/3) for x,y in p]
''').replace('''class="rm-f-paper rm-s-building" d="{path(q)}"''','''class="rm-f-paper rm-s-decoration" d="{curve(q,S_TIPS[i])}"''')
s=s.replace("# shells, from",'''S_TIPS={1:(0,10),2:(0,4),3:(0,4),4:(0,3),5:(0,8)}
def curve(q,tips):
    # smooth through the points, sharp at the two tips
    n=len(q);f=lambda p:f'{p[0]:.1f},{p[1]:.1f}';o='M'+f(q[0]);g=.17
    for i in range(n):
        a,b,c,d=q[i-1],q[i],q[(i+1)%n],q[(i+2)%n]
        u=b if i in tips else (b[0]+g*(c[0]-a[0]),b[1]+g*(c[1]-a[1]))
        v=c if (i+1)%n in tips else (c[0]-g*(d[0]-b[0]),c[1]-g*(d[1]-b[1]))
        o+=f' C{f(u)} {f(v)} {f(c)}'
    return o+' Z'
# shells, from''')
# tips clear of the walls
s=s.replace("(330,605),(345,628),(348,624),(342,596)","(328,580),(334,592),(338,590),(336,580)").replace("5:[(207,1560),(181,1577)","5:[(201,1568),(181,1579)").replace("(74,1752),(81,1754)","(78,1742),(84,1744)")
open('scratch/build.py','w').write(s)
