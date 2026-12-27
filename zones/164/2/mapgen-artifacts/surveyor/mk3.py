import json
exec(open('scratch/mk2.py').read().replace("print(","(lambda *a:0)("))
ops=t['trims'][0]['ops']
f=next(o for o in ops if 'names' in o); f['names']+=["ad_bukiko00","db02_tansu"]; f['why']="furniture and stores: crates, barrels, sacks, shelves, wardrobes, weapon racks, beds, tables, bottles, papers; one stands beside them, not on them"
w="tops of the door arches, inside the wall over the doorways; the floor below is one storey lower"
ops[8:8]=[{"op":"notfloor","box":[188,190,256,304],"h":[3.4,6.4],"why":w},{"op":"notfloor","box":[256,287,272,304],"h":[3.4,6.4],"why":w},{"op":"notfloor","box":[304,197,310,204],"h":[9.2,12.8],"why":w}]
for o in ops:
    if o.get('ids')==["0:6000","0:6007","0:6008"]: o['ids'].insert(0,"0:5999"); 
    if o['why'].startswith('roofs of two'): o['why']=o['why'].replace('two open huts','the two open huts')
json.dump(t,open('out/trim.json','w'),indent=1)
