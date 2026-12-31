s=open('scratch/draw.py').read()
s=s.replace("    add('half-dome-'+n,","""    q=[tuple(map(float,w.split(','))) for w in re.findall(r'\\d+,\\d+',d)]
    A=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]));sg=1 if A>0 else -1
    # each side moved 2 px inwards, so the thin wall keeps its width
    L=[]
    for a,b in zip(q,q[1:]+q[:1]):
        ex,ey=b[0]-a[0],b[1]-a[1];l=math.hypot(ex,ey);nx,ny=-ey/l*sg,ex/l*sg
        L.append((a[0]+2*nx,a[1]+2*ny,ex,ey))
    w=[]
    for (x1,y1,ax,ay),(x2,y2,bx,by) in zip(L[-1:]+L[:-1],L):
        den=ax*by-ay*bx
        t=((x2-x1)*by-(y2-y1)*bx)/den if abs(den)>1 else 0
        w.append('%.1f,%.1f'%((x1+ax*t,y1+ay*t) if abs(den)>1 else (x2,y2)))
    d='M'+' L'.join(w)+' Z'
    add('half-dome-'+n,""")
s=s.replace("(819,1142),(939,1433),(1227,1317)","(823,1143),(941,1429),(1223,1315)").replace('r="6"','r="5"')
open('scratch/draw.py','w').write(s)
