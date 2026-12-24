import re,sys
from lxml import etree
t=etree.parse('walls.svg')
for e in t.iter():
    i=e.get('id') or ''
    if i.startswith('wall-t'):
        d=e.get('d') or e.get('points') or str(dict(e.attrib))
        print(i[5:], e.get('data-trim'), e.get('data-kind'), e.get('data-h'), d)
