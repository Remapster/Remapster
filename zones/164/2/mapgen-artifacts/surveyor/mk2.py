import json,re,subprocess
exec(open('scratch/mk.py').read())
t=json.load(open('out/trim.json'))
o=subprocess.run(['./mg','extract','meshes','164/2','--name','db02_'],capture_output=True,text=True).stdout
names=set(re.findall(r'\b_?db02_\w+',o))
pat=re.compile(r'db02_(box|tana|bed|makura|mofu|taru|table|cart|hukuro|bin|kami|kamiset|tubo|isu|tukiko)(_|$)')
use=sorted(n for n in names if pat.search(n))
print(sorted(names-set(use)))
t['trims'][0]['ops'].insert(8,{"op":"notfloor","names":use,"why":"furniture and stores: crates, barrels, sacks, shelves, beds, tables, bottles, papers; one stands beside them, not on them"})
json.dump(t,open('out/trim.json','w'),indent=1)
