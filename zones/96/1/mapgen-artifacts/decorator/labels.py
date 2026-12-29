import json
f='out/labels.json'; D=json.load(open(f)); L={l['id']:l for l in D['labels']}
def put(k,ang,gap,x,y,al,wrap,note):
    l=L['exit.zone_line:'+k]; ax,ay=l['anchor']['map']
    l['arrow'].update(angle=ang,gap=gap)
    l['label'].update(offset=[round(x-ax,1),round(y-ay,1)],align=al,valign='middle',wrap=wrap); l['note']=note
g='gamemap: printed once for the three eastern exits at (1465, 685); '
put('z2o8',350,52,1225,508,'left',320,g+'each exit has its own here, as they are over 160 px apart')
put('z2o6',10,56,1258,756,'left',320,g+'moved between two grid lines')
put('z2o4',10,60,1230,880,'left',320,g+'each exit has its own here, as they are over 160 px apart')
put('z2o2',340,46,1800,905,'center',320,'exits: exits.json; the game map does not show this exit')
put('z2o0',137,51,400,1910,'center',345,'gamemap: printed at (700, 1840); moved to the head of the arrow, which follows the road')
s=json.load(open('water-names.json'))['labels'][0]
s['note']='gamemap: printed at (384, 640); place and line breaks from water-names.json'
D['labels']=[l for l in D['labels'] if l['id']!=s['id']]+[s]
json.dump(D,open(f,'w'),indent=1,ensure_ascii=False)
