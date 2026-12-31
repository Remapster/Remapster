import re
s=open('drawing.svg').read()
def pts(i):
    t=re.search(r'<path id="%s"[^>]*? d="([^"]+)"'%re.escape(i),s).group(1)
    return [tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',t)]
order="ledge-te9be3 wall-tf2056 ledge-1 wall-t15a00 ledge-t4f421 wall-7 ledge-tc600f wall-8 ledge-tc8f37 wall-9 ledge-tcc6f0 wall-t1ce27 ledge-t76c52 wall-tff974 ledge-t47907".split()
out=[]
for i in order:
    p=pts(i)
    if not out:
        if p[0][0]>p[-1][0]: p=p[::-1]
    elif p[-1]==out[-1]: p=p[::-1]
    assert not out or p[0]==out[-1],(i,p[0],p[-1],out[-1])
    out+=p if not out else p[1:]
print('<path id="water.bed" class="rm-f-pond" data-layer="water" d="M'+' L'.join('%g,%g'%q for q in out)+' Z"/>')
