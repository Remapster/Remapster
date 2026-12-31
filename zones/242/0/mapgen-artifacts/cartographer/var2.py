import sys,re
v=sys.argv[1];t=open('scratch/r1base.svg').read()
T=1190 if v!='F' else 1180
xl,xr=(1377,1477) if v!='F' else (1376,1476)
def sub(i,a,b):
    global t
    m=re.search(r'<path id="%s" .*?/>'%i,t); s=m.group(0); assert a in s,(i,a,s)
    t=t.replace(s,s.replace(a,b))
# take away what lies under the strip
sub('floor-3','1445,1228 L1443,1185',f'1478,1228 L{xr},{T} L1443,{T}')
sub('wall-tba19b','M1445,1228 L1443,1185',f'M1443,{T}')
sub('floor-2','L1379,1228 L1368,1171',f'L1379,1228 L{xl},{T} L1368,1171')
sub('floor-2','L1432,1150 L1443,1185',f'L1432,1150 L1443,{T}')
sub('wall-t5bd6c','M1443,1185',f'M1443,{T}'); sub('wall-t5bd6c','L1379,1228',f'L{xl},{T}')
strip=f'M1379,1228 L{xl},{T} L{xr},{T} L1478,1228 Z'
new=f'<path id="floor-5" class="rm-f-floor_built" data-layer="context" d="{strip}"/>'
if v=='E': new+=f'<path id="wall-2" class="rm-s-wall_built" data-layer="walls" d="M1379,1228 L{xl},{T}"/>\n<path id="wall-3" class="rm-s-wall_built" data-layer="walls" d="M1478,1228 L{xr},{T}"/>'
if v=='G': new=new.replace('/>',' data-covered="no"/>')
i=t.index('<path id="wall-t76693"'); t=t[:i]+new+'\n'+t[i:]
t=re.sub(r'<path id="wall-1" .*?/>\n?','',t)
open('out/drawing.svg','w').write(t)
