import sys,re
v=sys.argv[1];t=open('scratch/r1base.svg').read()
def sub(i,a,b):
    global t
    m=re.search(r'<path id="%s" .*?/>'%i,t); s=m.group(0); assert a in s,(i,a,s)
    t=t.replace(s,s.replace(a,b))
if v in 'HJ':
    g=4; T=1190; xl,xr=1377,1477
    sub('floor-3','1445,1228 L1443,1185',f'{1478+g},1228 L{xr+g},{T-g-4} L1443,{T-g-4}')
    sub('wall-tba19b','M1445,1228 L1443,1185',f'M1443,{T-8}')
    sub('floor-2','L1379,1228 L1368,1171',f'L{1379-g},1228 L{xl-g},{T} L1368,1171')
    sub('wall-t5bd6c','M1443,1185',f'M1443,{T-8}'); sub('wall-t5bd6c','L1379,1228',f'L{xl-g},{T-6}')
    new=f'<path id="floor-5" class="rm-f-floor_built" data-layer="context" d="M1379,1228 L{xl},{T} L{xr},{T} L1478,1228 Z"/>'
    if v=='J': new=new.replace('/>',' data-covered="no"/>')
    i=t.index('<path id="wall-t76693"'); t=t[:i]+new+'\n'+t[i:]
    t=re.sub(r'<path id="wall-1" .*?/>\n?','',t)
else:
    # closed terrace end: solid from the terrace's inner wall to its outer end
    sub('wall-t98e97','M1478,1228','M1445,1228')
    sub('wall-1','L1478,1228','L1445,1228')
    if v=='K': t=re.sub(r'<path id="wall-1" .*?/>\n?','',t)
open('out/drawing.svg','w').write(t)
