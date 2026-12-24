import json
p='out/labels.json';o=json.load(open(p))
G='exits.json: the name of the zone it leads to'
def ex(i,anchor,arrow,off,al,va,note):
    for l in o['labels']:
        if l['id']=='exit.zone_line:'+i:
            l['anchor']['map']=anchor;l['arrow']=dict(zip(('angle','gap','length'),arrow))
            l['label'].update(offset=off,align=al,valign=va);l['note']=note
ex('z332',[704,784],(180.0,12,76),[-104,0],'right','middle','gamemap: printed at (436, 783); arrow from the west end of the faint canyon')
ex('z334',[1038,1587],(90.0,6,46),[0,64],'center','top','gamemap: printed at (1070, 1664) on two lines; one line fits here, under the end of the way')
ex('z330',[558,1326],(180.0,8,70),[-88,-8],'right','middle',G+'; not printed on the game map')
ex('z336',[1248,532],(270.0,6,64),[0,-90],'center','bottom',G+'; not printed on the game map')
for i,a in dict(z338=180.,z33a=90.,z33c=270.,z33e=180.,z33g=270.,z33i=270.).items():
    for l in o['labels']:
        if l['id'].endswith(i): l['arrow']={'angle':a,'gap':2,'length':26};l['note']=G+'; not printed on the game map'
o['labels']=[l for l in o['labels'] if l['id']!='water.sea-of-shumeyo']
o['labels'].append({"id":"water.sea-of-shumeyo","type":"water_name","anchor":{"map":[1645,1003]},"label":{"text":"Sea\nof\nShumeyo","offset":[0,0],"align":"center","valign":"middle"},"note":"gamemap: printed at (1645, 1003), on three lines"})
json.dump(o,open(p,'w'),indent=1)
