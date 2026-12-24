import json,subprocess
t=json.load(open('out/trim.json'));p,b=t['trims']
d=["dammy_%02d"%i for i in (1,2,3,4,5,6,8,9,10,11)]
wa=sorted({l.split('|')[1].strip() for l in subprocess.run(['./mg','extract','meshes','243','--name','en_wa'],capture_output=True,text=True).stdout.splitlines() if '| en_wa' in l})
k={"op":"keep","names":wa+["en_tou1","en_tou2","en_tou3"]+["tuuro%02d"%i for i in range(1,12)],"why":"the outer ring, the arc and the free-standing platforms of the game map: no floor under them"}
p['target']=[{"source":"main"}]+[{"source":"sa%d"%i} for i in (438,439,440,441)]
p['ops']=[p['ops'][0],k]+[o for o in p['ops'][1:] if o['op']=='drop' and '_ju_w06_h' in o['names']]
b['ops']=[o for o in b['ops'] if not(o['op']=='drop' and 'dammy_01' in o['names'])]
i=[n for n,o in enumerate(b['ops']) if o['op']=='cut'][-1]+1
b['ops'].insert(i,k)
for x in (p,b): x['ops'].append({"op":"drop","names":d,"why":"black boxes round the rooms that cover their floors; each room has its own floor and walls"})
json.dump(t,open('out/trim.json','w'),indent=1)
