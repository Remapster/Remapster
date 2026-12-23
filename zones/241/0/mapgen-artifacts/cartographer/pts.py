import sys,re
import xml.etree.ElementTree as ET
want=sys.argv[1].split(',')
for g in ET.parse('walls.svg').getroot().iter():
    i=(g.get('id') or '').replace('wall-t','')
    if i in want or want==['all']:
        s=g.get('d') or g.get('points') or ''
        subs=[q for q in re.split('[Mm]',s) if q.strip()]
        print(i,g.get('data-kind') or '','|'.join(' '.join(f'{n}:{a}' for n,a in enumerate(re.findall(r'-?[\d.]+,-?[\d.]+',q)))+(' Z' if 'z' in q.lower() else '') for q in subs))
