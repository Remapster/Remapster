import json
d=json.load(open('scratch/labels.start.json')); L={l['id'][-4:]:l for l in d['labels']}
def ex(k,a,ang,ln,off,al,va,wrap,why,gap=8):
    l=L[k]; l['anchor']={'map':a}; l['arrow']={'angle':ang,'gap':gap,'length':ln}
    l['label'].update(offset=off,align=al,valign=va,wrap=wrap); l['note']+='; '+why
ex('z358',[816,575],270,40,[0,-68],'center','bottom',400,'arrow starts at the end of the drawn tunnel')
ex('z356',[1200,639],270,40,[0,-68],'center','bottom',400,'arrow starts at the end of the drawn tunnel')
ex('z352',[1344,1040],300,44,[56,-90],'center','bottom',200,'one label for both exits (E-05); arrow at the end of the north tunnel, as the south one ends at the coast; wrapped to stay on land')
ex('z350',[832,1328],180,40,[-60,-22],'center','bottom',160,'arrow starts at the end of the drawn tunnel; the name stands on the land above, wrapped to fit between coast and tunnel, as below lies the sea')
sea=json.load(open('water-names.json'))['labels'][0]; sea['note']='gamemap: position and line breaks from water-names.json'
d['labels']+=[sea,
 {'id':'outpost','type':'building','anchor':{'map':[867,1077]},'label':{'text':'Outpost','offset':[-131,-20],'align':'right','valign':'middle'},'leader':{'points':[],'shape':'straight','start':'dot'},'note':'gamemap: printed at (660, 1005); moved down so that its leader does not run along the cliff'},
 {'id':'twilight-beach','type':'region','anchor':{'map':[1090,1140]},'label':{'text':'Twilight\nBeach','offset':[104,-18],'align':'center','valign':'middle'},'note':'gamemap: printed at (1138, 1163); region, as its two lines do not fit between beach and tunnel in the place size'}]
json.dump(d,open('out/labels.json','w'),indent=1,ensure_ascii=False)
