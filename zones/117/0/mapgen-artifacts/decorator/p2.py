import json
s=open('scratch/gen.py').read()
a="('h',1103,1254,1.05,1),('h',1142,1266,.95,0)"; assert a in s
s=s.replace(a,"('h',1160,1264,.92,1),('h',1194,1330,.95,0),('h',1236,1334,1.05,1)")
open('scratch/gen.py','w').write(s)
D=json.load(open('out/labels.json'))
for l in D['labels']:
    if l['id']=='crag': l['label']['offset']=[290,-60]; l['leader'].update(points=[[60,-60]]); l['note']='gamemap: printed at (1609, 677); nearer to the canyon, with the leader the game map draws'
    if l['id']=='ahropahgo-pass': l['anchor']['map']=[1082,1286]; l['label']['wrap']=170; l['note']="gamemap: printed at (1082, 1322); wrapped and a little higher, as one line would cross the walls of the ways; region is the type of a pass, so the size stays"
json.dump(D,open('out/labels.json','w'),indent=1)
