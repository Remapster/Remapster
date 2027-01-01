import json
p='out/labels.json'; d=json.load(open(p))
d['labels']=[l for l in d['labels'] if l['id']!='dynamis-buburimu']
d['labels'].append({"anchor":{"map":[1150,1097]},"id":"dynamis-buburimu",
"label":{"align":"left","offset":[47,88],"text":"Dynamis -\nBuburimu","valign":"middle"},
"leader":{"points":[[84,58]],"shape":"straight","start":"dot"},
"link":{"zone":40},
"note":"brief: the way into Dynamis - Buburimu (40) at (1165, 1100), named as the remark dynamis-name asks. On two lines on the empty land to the east, as one line does not fit between the cliffs. The dot stands in the middle of the way, as the given point lies on its cliff line",
"type":"door"})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/decor.svg'; s=open(p).read()
a='L799,883 L821,882 L877,882 L892,883 L900,884'; b='L799,883 L821,882 L845,882 L855,883 L865,885 L885,885 L892,885 L900,885'
c='L899,877 L885,876 L814,876'; e='L899,878 L890,879 L865,879 L855,877 L845,876 L814,876'
if a in s:
    assert s.count(a)==1==s.count(c); s=s.replace(a,b).replace(c,e); open(p,'w').write(s)
