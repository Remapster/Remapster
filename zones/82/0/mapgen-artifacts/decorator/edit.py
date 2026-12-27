import json,re
p='out/decor.svg'; s=open(p).read()
for i in ['hill-e-4','hill-e-5','tree-16','water.pond-east','edge.pond-east']:
    s,n=re.subn(r'<(?:use|path) id="%s"[^>]*/>\n'%re.escape(i),'',s); assert n==1,i
a,b='M1352,946 L1363,936','L1357,932 L1349,940 L1300,940'
i=s.index(a); j=s.index(b)+len(b); assert 0<j-i<250
s=s[:i]+'M1344,940 L1300,940'+s[j:]
assert s.count('L1300,948 L1350,947 Z')==1
s=s.replace('L1300,948 L1350,947 Z','L1300,948 L1344,947 Z')
open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p)); n=len(d['labels'])
d['labels']=[l for l in d['labels'] if l['id']!='region.spore-hollow']; assert len(d['labels'])==n-1
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
p='out/handoff.json'; h=json.load(open(p)); m={e['id']:e for e in h}
e=m['crystals-mushrooms-gone']; e['text']="The four crystals (places 4, 6, 8) and the mushrooms of Spore Hollow (place 10) of the original are left out on purpose: the game no longer has them, and the views show bare ground or rock there."
e=m['road-at-palisades']; e['applies_to']={"box":[1255,955,1275,985]}
e['text']="The road runs past the end of the palisade wall-61 (J-8), as the game map and the texture show it. svgq decor-check names it; it is no mistake. At wall-58 (K-7) the road now ends at the palisade, by E-11."
h+=[{"id":"spore-hollow-name-gone","for":["reviewer"],"meant":True,"applies_to":{"box":[1352,785,1548,972]},"text":"The name Spore Hollow is left out on purpose (E-11), though this game map prints it. The brief's place 10 has the mushrooms of the original (kino_a01) at (1360, 784) to (1440, 856), on the land the palisade wall-58 closes, so the name is taken to belong to that land and not to the open valley of L-6. This is a judgement: no file says it outright. The road, a tree and two hills behind wall-58 are gone too."},
{"id":"pond-j9-gone","for":["reviewer"],"meant":True,"applies_to":{"box":[1217,1104,1360,1232]},"text":"The pond at (1297, 1168) is left out on purpose: it lies behind the palisade wall-59 (E-11). The hills round it stay: they stand on the rock that borders the open valleys, not on the closed land."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
