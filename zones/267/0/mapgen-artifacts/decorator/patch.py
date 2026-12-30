s=open('scratch/arrows.py').read()
s=s.replace("def clear(x,y,a,near):","def clear(x,y,a,near,f=1):").replace("(v-AY)*K; P","(v-AY)*K*f; P")
a=s.index("    b=None\n    for dx"); b=s.index("AREA=")
s=s[:a]+'''    b=None
    for dx in (-2,-1,0,1,2):
        for dy in (-2,-1,0,1,2):
            for da in range(-12,13,3):
                for fl in (1,-1):
                    c=clear(x+dx,y+dy,a+da,near,fl)
                    sc=min(c[0],2)-.12*math.hypot(dx,dy)-.01*abs(da)
                    if b is None or sc>b[0]: b=(sc,c,x+dx,y+dy,a+da,fl)
    _,c,X,Y,A2,fl=b
    print(n,'given',(x,y),'->',(X,Y),A2,fl,'%.1f'%c[0],c[1])
    f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
    tr=([f'rotate({A2} {X} {Y})'] if A2 else [])+([f'translate(0 {2*Y}) scale(1 -1)'] if fl<0 else [])
    out.append((n,X,Y,f'<use id="one-way.cave-{n}" href="#rm-one-way" data-layer="decorations" x="{f(X-AX*K)}" y="{f(Y-AY*K)}" width="33.6" height="12"'+(f' transform="{" ".join(tr)}"' if tr else '')+'/>'))
'''+s[b:]
s=s.replace('x="1350.8" y="912.4" width="18.4" height="29.4" transform="translate(2720 0) scale(-1 1)"','x="1348" y="910" width="18" height="28.8" transform="translate(2714 0) scale(-1 1)"')
open('scratch/arrows.py','w').write(s)
