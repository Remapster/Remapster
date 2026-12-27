import json
d=json.load(open('labels.json')) if False else json.loads(open('out/labels.json').read())
L={l['id'].split(':')[1]:l for l in d['labels']}
def put(k,ang,gap,ln,off,al,va):
    l=L[k]; l['arrow']={'angle':ang,'gap':gap,'length':ln}; l['label'].update(offset=off,align=al,valign=va)
put('z0c0',180,44,84,[-146,-20],'right','middle')
put('z0c2',136.6,52,40,[-76,116],'right','middle')
put('z0ca',180,42,52,[-112,14],'right','middle')
put('z0cc',0,42,84,[50,-83],'left','middle')
put('z0ce',281.3,51,52,[25,-168],'center','middle')
if 'z0c4' not in L:
    for k,at,a in [('z0c4',[760.64,1119.2],(180,42,84)),('z0c6',[673.68,1184.08],(214.4,46,40)),('z0c8',[576.08,1281.36],(262,40,40))]:
        d['labels'].append({'id':'exit.zone_line:'+k,'type':'exit','style':'label.exit','anchor':{'map':at},
          'arrow':dict(zip(('angle','gap','length'),a)),'label':{'text':'','offset':[0,0],'align':'center'},'link':{'zone':11},
          'note':'brief: the arrow alone; the name is that of exit.zone_line:z0c2, shared (E-05)'})
for k,o in (('z0c4',[-60,0]),('z0c6',[-15,-60]),('z0c8',[30,-42])):
    next(x for x in d['labels'] if x['id'].endswith(k))['label']['offset']=o
json.dump(d,open('out/labels.json','w'),indent=1)
