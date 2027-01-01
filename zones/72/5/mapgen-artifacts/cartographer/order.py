L=open('out/drawing.svg').read().split('\n')
for n in (9,11,12):
    i=next(k for k,l in enumerate(L) if f'id="wall-{n}.1"' in l)
    j=next(k for k,l in enumerate(L) if f'id="wall-{n}.2"' in l)
    L.insert(i,L.pop(j))
open('out/drawing.svg','w').write('\n'.join(L))
