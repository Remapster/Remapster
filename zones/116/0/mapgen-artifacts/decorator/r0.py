import json,re
p='out/decor.svg'; s=open(p).read()
old='M0,1812 L60,1812 L100,1816 L102,1818'
assert s.count(old)==1
s=s.replace(old,'M0,1864 L64,1841 L71,1838 L80,1836 L86,1833 L91,1829 L94,1822 L100,1816 L102,1818')
open(p,'w').write(s)
d=json.load(open('out/labels.json')); w={l['id']:l for l in json.load(open('water-names.json'))['labels']}
M={'river.zanbibi':('water.zanbibi-river','printed at (1579, 778)'),'river.nompipi':('water.nompipi-river','printed at (1630, 1131)'),
'lake.tepokalipuka':('water.lake-tepokalipuka','printed at (725, 1345) with a leader'),'sea.pamtam':('water.pamtam-straits','printed at (807, 1860)')}
for i,l in enumerate(d['labels']):
    if l['id'] in M:
        k,n=M[l['id']]; e=dict(w[k]); e['note']=f'gamemap: {n}; position and line breaks from water-names.json'
        d['labels'][i]=e
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False); open('out/labels.json','a').write('\n')
