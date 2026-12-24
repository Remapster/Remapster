import re,xml.etree.ElementTree as E
for e in E.parse('walls.svg').getroot().iter():
    i=e.get('id') or ''
    if not i.startswith('wall-'): continue
    p=e.get('points') or e.get('d')
    n=[float(v) for v in re.findall(r'-?[\d.]+',p)]
    P=list(zip(n[::2],n[1::2]))
    if i[6:] not in ("c6d1b","18056","89e0c"): continue
    print(i[6:],e.get('data-trim') or e.get('data-layer'),e.get('data-kind') or '',' '.join('%d,%d'%q for q in P),' | st',' '.join('%d,%d'%(x*.866+y*.5,x*.5-y*.866) for x,y in P))
