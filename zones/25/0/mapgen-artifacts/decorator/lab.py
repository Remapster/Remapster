import json
L=json.load(open('scratch/labels0.json'))
E={'z0p0':([1464,838],15,14,84,[118,30]),'z0p2':([1431,1097],8,18,52,[92,16]),'z0p4':([1462,1238],12,14,52,[88,18]),'z0p6':([1010,496],0,14,52,[88,2])}
for l in L['labels']:
    an,ang,gap,ln,off=E[l['id'][-4:]]
    l['anchor']['map']=an; l['arrow']={'angle':ang,'gap':gap,'length':ln}
    l['label'].update(offset=off,wrap=420); l['note']+='; the arrow starts where the drawn road ends'
def w(i,t,txt,x,y,wrap,note,px):
    L['labels'].append({'id':i,'type':t,'anchor':{'map':[x,y]},'label':{'text':txt,'offset':[0,0],'align':'center','valign':'middle','wrap':wrap},'note':f'gamemap: printed at {px}{note}'})
w('water.cascade','water_name','Cascade Edellaine',668,512,150,'; kept between the coast line and the pool',(655,498))
w('water.river','water_name','Rafeloux River',1115,620,240,'; on one line, clear of the bank',(1140,650))
w('water.sea','water_name','Sea\nof\nZafmlug',684,1792,200,'; over three lines as printed',(684,1755))
json.dump(L,open('out/labels.json','w'),indent=1)
