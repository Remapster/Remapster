import json
p='out/labels.json'; d=json.load(open(p))
d['labels']=[l for l in d['labels'] if l['id']!='teleport.dynamis_hieroglyphics:41']
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
