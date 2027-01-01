import json,math,sys
sys.path.insert(0,'scratch')
from arrows import test,sweep
if len(sys.argv)>1:
    sweep('mid',(1008,1072),25,range(800,906,4),(710,713,716),8); sys.exit()
P='out/labels.json'; d=json.load(open(P)); by={l['id']:l for l in d['labels']}
#      tower        gap  label middle  tip
M={'z33g':((1008,1072),25,(842,676),(896,711)),
   'z33c':((1104,912),23,(994,676),(1022,713)),
   'z338':((1232,1040),20,(1338,1396),(1331,1361)),
   'z33a':((1072,1296),25,(1197,1396),(1182,1366))}
for k,(t,g,c,tip) in M.items():
    l=by['exit.zone_line:'+k]; r=test(t,tip,g); print(k,r)
    l['arrow']={'angle':r[3],'gap':g,'length':r[4]}
    l['label']['offset']=[c[0]-t[0],c[1]-t[1]]
    l['note']="exits.json: the name of the zone it leads to; not printed on the game map. Placed and arrowed after feedback psoxja-one-arrow; moved clear of the far cliffs drawn on 2027-01-01"
by.pop('dynamis',None)
d['labels']=[l for l in d['labels'] if l['id']!='teleport.dynamis' and l['id']!='door.dynamis']
d['labels'].append({"id":"door.dynamis","type":"door","anchor":{"map":[801,1361]},
 "label":{"text":"Dynamis - Beaucedine","offset":[0,125],"align":"center","valign":"middle"},
 "leader":{"points":[],"shape":"straight","start":"dot","attach":"top"},
 "note":"feedback: dynamis-name; brief: exits, Dynamis - Beaucedine (134) at (800, 1356). The way is too narrow for the name, so it stands below with a leader; the dot is in the middle of the way"})
json.dump(d,open(P,'w'),indent=2,ensure_ascii=False)
