import json
ex=json.load(open('scratch/exits0.json'))['labels']
E={e['id']:e for e in ex}
def e(id,anchor,gap,length,off,al,va,note):
  x=E[id]; x['anchor']={'map':anchor}; x['arrow'].update(gap=gap,length=length)
  x['label'].update(offset=off,align=al,valign=va); x['note']=note+'; '+x['note']
e('exit.zone_line:z1c4',[1516,1024],10,66,[98,0],'left','middle','gamemap: printed at (1797, 964); lowered to stay between two grid lines, the arrow at the end of the drawn road')
e('exit.zone_line:z1c0',[627,935],10,84,[-106,-39],'right','middle','gamemap: printed at (430, 899); the arrow at the end of the drawn road')
e('exit.zone_line:z1c2',[806,627],8,44,[54,-88],'center','bottom','gamemap: printed at (895, 516); the arrow at the end of the drawn road')
E['exit.zone_line:z1c2']['label']['wrap']=420; E['exit.zone_line:z1c0']['label']['wrap']=240;E['exit.zone_line:z1c4']['label']['wrap']=260
e('exit.residential:zmrw',[1216,1327],8,84,[138,81],'left','middle','gamemap: printed at (1480, 1409)')
E['exit.residential:zmrw']['label']['wrap']=260
out=list(ex)
def a(id,ty,text,anchor,off,note,al='center',va='middle',leader=None,**k):
  d={'id':id,'type':ty,'anchor':{'map':anchor},'label':{'text':text,'offset':off,'align':al,'valign':va},'note':note}
  d['label'].update(k)
  if leader: d['leader']=leader
  out.append(d)
exec(open('scratch/names.py').read())
json.dump({'units':'px','labels':out},open('out/labels.json','w'),indent=1,ensure_ascii=False)
