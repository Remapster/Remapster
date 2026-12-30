import re
p='out/drawing.svg'; L=open(p,encoding='utf-8').read().split('\n')
pit={'ledge-972':'floor-29','ledge-t65edc.1':'floor-30','ledge-971':'floor-31'}
gone={'floor-29','floor-30','floor-31','ledge-979','ledge-980','ledge-981'}
idof=lambda l:(re.search(r' id="([^"]+)"',l) or [0,None])[1]
d={idof(l):re.search(r' d="([^"]+)"',l)[1] for l in L if idof(l) in pit.values()}
assert len(d)==3
out=[]
for l in L:
    i=idof(l)
    if i in gone: continue
    if i in pit: l=re.sub(r' d="[^"]+"',f' data-pit="1" d="{d[pit[i]]}"',l)
    out.append(l)
open(p,'w',encoding='utf-8').write('\n'.join(out))
