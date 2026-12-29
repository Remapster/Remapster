import re
s=open('scratch/draw.py').read()
# post-step: join walls that share an end point into one line, keeping the first id
s=s.replace("s=open('out/drawing.svg').read()","""
def join(out):
    t='\\n'.join(out); pat=re.compile(r'<polyline id="([^"]+)"[^>]*points="([^"]+)"/>')
    L=[[m[1],m[2].split(),m[0]] for m in pat.finditer(t)]
    go=True
    while go:
        go=False
        for a in L:
            for b in L:
                if a is b: continue
                for pa in (a[1],a[1][::-1]):
                    for pb in (b[1],b[1][::-1]):
                        if not go and pa[-1]==pb[0]:
                            a[1]=pa+pb[1:]; t=t.replace(b[2]+'\\n',''); L.remove(b); go=True; break
                    if go: break
                if go: break
            if go: break
    for i,p,old in L: t=t.replace(old,w(i,' '.join(p)))
    return [t]
out=join(out)
s=open('out/drawing.svg').read()""")
open('scratch/draw.py','w').write(s)
