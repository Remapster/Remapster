import json
d=json.load(open('out/trim.json'))
import subprocess,re
t=open('scratch/names.txt').read().split()
plants=sorted(n for n in t if re.match(r'_go_|_goz_(hayashi|ku)|_fr_|_fl_|_bk_',n))
for tr in d['trims']:
    tr['ops']=[o for o in tr['ops'] if o['op']!='drop']
d['trims'][0]['ops'].insert(1,{"op":"drop","names":plants,"why":"trees, bushes and ferns: they stand on the ground everywhere and their low leaves hide it"})
json.dump(d,open('out/trim.json','w'),indent=1);print(plants)
