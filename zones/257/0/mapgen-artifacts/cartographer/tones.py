from lxml import etree
import re
t=etree.parse('preview/map.svg')
for e in t.iter():
    if isinstance(e.tag,str) and (e.get('id') or '').startswith('tone.'):
        v=re.findall(r'([\d.]+),([\d.]+)',e.get('d') or '')
        print('  ',e.get('id'),e.get('fill'),len(v),[round(4*f(float(q[i]) for q in v)) for f,i in((min,0),(min,1),(max,0),(max,1))] if v else dict(e.attrib))
