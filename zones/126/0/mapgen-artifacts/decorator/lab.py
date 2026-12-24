import json
p='out/labels.json'; d=json.load(open('scratch/base-labels.json'))
L={l['id']:l for l in d['labels']}
def ex(i,gap,length,angle,off,align,valign,wrap,note):
    l=L[i]; l['arrow']={'angle':angle,'gap':gap,'length':length}
    l['label'].update(offset=off,align=align,valign=valign,wrap=wrap); l['note']+='. '+note
ex('exit.zone_line:z3i2',54,84,180.0,[-78,-130],'center','middle',260,'Label moved above its arrow: west of the arrow it would cross the coast')
ex('exit.zone_line:z3i4',108,84,180.0,[-147,91],'center','middle',200,'Label moved under its arrow, in three lines: west of the arrow it would cross the coast, and no free land here is wide enough for two lines')
ex('exit.zone_line:z3i0',46,84,90.0,[0,162],'center','middle',320,'The game map prints The Grand Duchy of Jeuno here; the exit leads to Port Jeuno')
d['labels']+=[
{'id':'place.delkfutts-tower','type':'building','anchor':{'map':[700,746]},'label':{'text':"Delkfutt's Tower",'offset':[-38,-213],'align':'center','valign':'middle','wrap':200},'leader':{'points':[[0,-100]],'shape':'straight','start':'none'},'note':"gamemap: printed at (576, 642); the cave this map adds lies there, so it stands north of the cave with a leader to the tower"},
{'id':'water.sea-of-shumeyo','type':'water_name','anchor':{'map':[1410,384]},'label':{'text':'Sea of Shumeyo','offset':[0,0],'align':'center','valign':'middle','wrap':130},'note':'gamemap: printed at (1410, 388)'}]
json.dump(d,open(p,'w'),indent=1)
