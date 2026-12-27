import re,json
d=open('drawing.svg').read(); p='out/decor.svg'; s=open(p).read()
w=[re.search(r'id="wall-%d"[^>]*? d="([^"]+)"'%n,d).group(1) for n in (9,10,11,12)]
pts=[a.replace('M','').replace('L','').split() for a in w]
seq=pts[0]+pts[1]+pts[2]+['1504,638','1536,640']+pts[3]
new='M'+' L'.join(seq)+' L2048,2048 L2048,0 L0,0 Z'
s,n=re.subn(r'(id="water\.sea"[^>]*? d=")[^"]+',lambda m:m.group(1)+new,s); assert n==1
open(p,'w').write(s)
p='out/labels.json'; j=json.load(open(p))
for l in j['labels']:
    if l['id']=='water.bastore-sea':
        l['anchor']['map']=[1672,1536]; l['label'].pop('offset',None)
        l['note']='gamemap: printed at (1690, 1560); position and line break from water-names.json'
    if l['id']=='fountain.promises':
        l['id']='water.fountain-of-promises'; l['type']='water_name'
        l['label']['offset']=[322-578,1040-1186]
        l['note']='gamemap: printed at (325, 1039); type, position and line break from water-names.json; leader kept as on the game map, as the name stands far from its pond'
    if l['id']=='fountain.partings':
        l['id']='water.fountain-of-partings'; l['type']='water_name'
        l['label']['offset']=[290-540,1252-1384]; l['leader']['points']=[[-110,-132]]
        l['note']='gamemap: printed at (287, 1235); type, position and line break from water-names.json (290, 1233), 19 px lower so that the grid line at y 1216 does not run through it (N-05); leader kept as on the game map'
json.dump(j,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
