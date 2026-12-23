import json
p='out/labels.json';d=json.load(open(p));L={l['id']:l for l in d['labels']}
def s(i,ang,gap,length,off,**k):
    l=L['exit.zone_line:'+i];l['arrow']={'angle':ang,'gap':gap,'length':length};l['label'].update(offset=off,**k);return l
s('z3d0',90,66,84,[0,161])['note']="exits.json: the exit label compose generates (rid:z3d0>z3b7); gamemap: printed at (645, 1728), moved up between two grid lines"
s('z3d8',270,44,84,[0,-138])['note']="exits.json: the exit label compose generates (rid:z3d8>z3e1); gamemap: printed at (802, 420)"
s('z3d2',57,44,70,[80,80],align='left',valign='top')['note']="exits.json: the exit label compose generates (rid:z3d2>z491, z3d4>z493); one label for both exits, 148 px apart; not on the game map"
l=s('z3d6',118,42,42,[-177,0],align='left',valign='top',wrap=170);l['style']='label.exit'
l['note']="exits.json: the exit label compose generates (rid:z3d6>z4a3); not on the game map; wrapped: on one line it does not fit between the walls beside its road"
L.pop('outpost',None)
d['labels']=[*L.values(),{"id":"outpost","type":"building","anchor":{"map":[960,1215]},"label":{"text":"Outpost","offset":[178,-150],"align":"center","valign":"middle"},"leader":{"points":[[170,-122]],"attach":"bottom","shape":"straight","start":"none"},"note":"gamemap: printed at (1255, 1060); moved west, off the north-east glade that the game map leaves out"}]
json.dump(d,open(p,'w'),indent=1)
