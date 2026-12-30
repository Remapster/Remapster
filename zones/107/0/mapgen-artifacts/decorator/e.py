import json,re
p='out/decor.svg';s=open(p).read()
old=re.search(r'<path id="lighthouse" .*?/>\n<path id="lighthouse-band".*?/>',s,re.S).group(0)
new='''<path id="lighthouse" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1601,1271 L1603,1255 L1602,1255 L1602,1250 L1604,1250 L1604,1245 L1606,1242 L1608,1245 L1608,1250 L1610,1250 L1610,1255 L1609,1255 L1611,1271 Z"/>
<path id="lighthouse-base" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1597,1287 L1598,1277 L1601,1271 L1611,1271 L1614,1277 L1615,1287 Z"/>'''
open(p,'w').write(s.replace(old,new))
p='out/labels.json';d=json.load(open(p))
for l in d['labels']:
    if l['id']=='region.vomp-hill':
        l['type']='region';l['label']['offset']=[78,-129]
        l['note']='gamemap: printed at (1203, 1098); just north-east of the hill in the region type, as vomp-hill-region-type asks; on the hill it would cross ledges'
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
