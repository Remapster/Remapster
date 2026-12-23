import re
import xml.etree.ElementTree as E
for e in E.parse('walls.svg').getroot().iter():
    i=e.get('id') or ''
    if i.startswith('wall-t'):
        p=e.get('points') or e.get('d')
        n=[float(x) for x in re.findall(r'-?[\d.]+',p)]
        xs,ys=n[::2],n[1::2]
        if max(xs)>470 and min(xs)<1720 and max(ys)>480 and min(ys)<1660: print(i[5:],e.get('data-kind') or '',' '.join('%d,%d'%(round(a),round(b)) for a,b in zip(xs,ys)))
