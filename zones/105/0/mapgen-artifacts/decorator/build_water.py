import re
s=open('drawing.svg').read()
def pts(i):
    d=re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,s).group(1)
    return [[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',p)] for p in d.split('M') if p.strip()]
def near(L,a): return min(range(len(L)),key=lambda i:abs(L[i][0]-a[0])+abs(L[i][1]-a[1]))
def seg(i,a,b):
    best=None
    for L in pts(i):
        m,n=near(L,a),near(L,b)
        e=sum(abs(L[m][k]-a[k])+abs(L[n][k]-b[k]) for k in(0,1))
        if best is None or e<best[0]: best=(e,L[m:n+1] if m<=n else L[n:m+1][::-1])
    assert best[0]<8,(i,a,b,best[0]); return best[1]
w=[]
c=pts('wall-67')[0]; w+=[(1204,0)]+c[2:]
w+=seg('wall-2',(1257,692),(1417,872))
w+=pts('wall-68')[0]+[(1545,1096)]+pts('wall-69')[0]+[(1473,1296)]+pts('wall-70')[0]
print([ (min(p),max(p)) for p in pts('wall-3')],[ (min(p),max(p)) for p in pts('wall-2')])
def best(a,b):
    for i in ('wall-3','wall-1','wall-2','wall-4','wall-5','wall-6','wall-7','wall-8'):
        try: r=seg(i,a,b)
        except Exception: continue
        if len(r)<60: print(i,len(r)); return r
    raise SystemExit('none')
w+=best((1264,1360),(1105,1262))
w+=pts('wall-71')[0]+[(446,2048),(2048,2048),(2048,0)]
isl=seg('wall-9',(1203,1423),(1260,1394))
f=pts('wall-9')[0]
# island ring: floor side from (1235,1456) back round to (1199,1424), then the rock side
i0=near(f,(1235,1456)); i1=near(f,(1200,1421))
ring=(f[i0:i1+1] if i0<=i1 else f[i1:i0+1][::-1])+pts('wall-72')[0]
def P(L):
    o=[]
    for x,y in L:
        q='%d,%d'%(round(x),round(y))
        if not o or o[-1]!=q:o.append(q)
    return 'M'+' L'.join(o)+' Z'
el='<path id="water.sea" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="%s %s"/>'%(P(w),P(ring))
o=open('out/decor.svg').read()
o=re.sub(r'<path id="water.sea"[^>]*/>\n','',o)
o=o.replace('<g id="coast" data-name="Coast">\n','<g id="coast" data-name="Coast">\n'+el+'\n')
open('out/decor.svg','w').write(o)
