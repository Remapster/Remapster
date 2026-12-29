# traced lines of the west half: id, trim, drop, points
import re,sys
import xml.etree.ElementTree as E
r=E.parse('walls.svg').getroot()
box=list(map(float,sys.argv[1:5])); mn=float(sys.argv[5]) if len(sys.argv)>5 else 40
for e in r.iter():
    t=e.tag.split('}')[-1]
    if t not in('path','polyline','polygon'):continue
    s=e.get('d') or e.get('points')
    n=list(map(float,re.findall(r'-?\d+\.?\d*',s)));P=list(zip(n[::2],n[1::2]))
    if not all(box[0]<=x<=box[2] and box[1]<=y<=box[3] for x,y in P):continue
    L=sum(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5 for a,b in zip(P,P[1:]))
    if L<mn: continue
    a={k:v for k,v in e.attrib.items() if k.startswith('data') and k!='data-also'}
    print(e.get('id'),{k[5:]:v for k,v in a.items()},'Z' if 'Z' in s or t=='polygon' else '',' '.join('%d,%d'%(round(x),round(y)) for x,y in P))
