import re,sys
import xml.etree.ElementTree as ET
r=ET.parse('walls.svg').getroot()
for e in r.iter():
    i=e.get('id') or ''
    if not i.startswith('wall-t'):continue
    d=e.get('d') or e.get('points') or str({k:e.get(k) for k in('x1','y1','x2','y2')})
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',d)]
    p=list(zip(n[::2],n[1::2]))
    xs=[a for a,b in p];ys=[b for a,b in p]
    L=sum(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5 for a,b in zip(p,p[1:]))
    if L<30 : continue
    lay=[k for k in e.attrib if 'layer' in k or 'trim' in k]
    if 'z' in d.lower(): c='Z'
    else: c=''
    pass
    print(i,e.get('data-kind'),c,' '.join(f'{a:.0f},{b:.0f}' for a,b in p))
