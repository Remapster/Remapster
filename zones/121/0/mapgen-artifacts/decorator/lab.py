import json
p='out/labels.json'
d=json.load(open(p)); L={l['id'][-4:]:l for l in d['labels']}
def s(k,off,al,va,ar,wrap,note):
    l=L[k]; l['label'].update(offset=off,align=al,valign=va,wrap=wrap); l['arrow'].update(ar); l['note']=note
s('z3d0',[0,150],'center','top',dict(angle=90,gap=70,length=62),320,'gamemap: printed at (640, 1728); moved up a little, between two grid lines')
s('z3d8',[0,-129],'center','bottom',dict(angle=270,gap=46,length=62),320,'gamemap: printed at (803, 421)')
s('z3d2',[118,0],'left','middle',dict(angle=0,gap=42,length=62),400,'exits: exits.json; the game map does not print this name. One label for the two exits to this zone')
s('z3d6',[-68.7,36.95],'center','middle',dict(angle=171,gap=36,length=17),400,'exits: exits.json; the game map does not print this name')
d['labels']=[l for l in d['labels'] if l['id']!='outpost']+[{"id":"outpost","type":"building","anchor":{"map":[972,1198]},"label":{"text":"Outpost","offset":[128,-79],"align":"left"},"leader":{"points":[],"shape":"straight","start":"none"},"note":"gamemap: printed at (1254, 1057); the north-east glades, which the game map leaves out, lie there, so it stands nearer to the outpost"}]
json.dump(d,open(p,'w'),indent=1)
