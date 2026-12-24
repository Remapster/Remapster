import re,sys
from lxml import etree
ts=open('scratch/traced.txt').read()
under=set(re.findall(r'^(wall-\w+).*UNDER',ts,re.M))
t=etree.parse('walls.svg')
for e in t.iter():
    i=e.get('id') if isinstance(e.tag,str) else None
    if not i or not i.startswith('wall-t'): continue
    d=e.get('points') or e.get('d')
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',d)]
    if e.get('d') and not re.fullmatch(r'[MLZz\d\s.,-]*',d): print('??',d[:80])
    xs,ys=n[::2],n[1::2]
    if min(xs)>1360 or max(xs)<650 or min(ys)>1660 or max(ys)<480: continue
    print(i+('*' if i in under else ''),e.get('data-kind') or '',e.get('data-trim') or e.get('data-layer') or '',re.sub(r'\s+',' ',d))
