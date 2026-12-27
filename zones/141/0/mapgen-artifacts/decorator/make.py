import json,subprocess
T=[(215,205),(215,242),(215,253),(233,279),(243,242),(245,254),(250,286),(256,211),(268,240),(269,256),(299,252),(300,189),(301,242)]
s=[]
for i,(u,v) in enumerate(T,1):
    x,y=u*4,v*4
    p=[(x-6,y),(x-3,y-5),(x+3,y-5),(x+6,y),(x+3,y+5),(x-3,y+5)]
    s.append(f'<path id="watchtower-{i}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="M'+' L'.join(f'{a},{b}' for a,b in p)+' Z"/>')
for i,x in enumerate((998,1023,1049,1126,1152,1178),1):
    s.append(f'<path id="war-machine-{i}" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="M{x-3},1231 L{x+3},1231 L{x+3},1247 L{x-3},1247 Z"/>')
t=open('decor.svg').read()
a='<g id="ground" data-name="Fort Ghelsba">\n'
assert a in t
open('out/decor.svg','w').write(t.replace(a,a+'\n'.join(s)+'\n'))
d=json.load(open('labels.json')) if json.load(open('labels.json')).get('labels') else json.loads(subprocess.check_output(['git','show','HEAD:./out/labels.json']))
L={l['id'][-4:]:l for l in d['labels']}
def ex(k,anchor,ang,gap,ln,off,al,why):
    l=L[k];l['anchor']={'map':anchor};l['arrow']={'angle':ang,'gap':gap,'length':ln};l['label'].update(offset=off,align=al);l['note']+='; '+why
ex('z3x0',[660,1007],180,10,84,[-114,0],'right','arrow starts at the end of the drawn road')
ex('z3x2',[1368,1011],-36,14,74,[112,-83],'left','one label for z3x2 and z3x4 (E-05), between the two ways')
ex('z3x6',[1030,1212],80,8,66,[12,107],'center','arrow starts at the end of the drawn tunnel; name south of the terrace, clear of its walls')
import copy
b=copy.deepcopy(L['z3x2']);b['id']='exit.zone_line:z3x4';b['anchor']={'map':[1382,845]};b['arrow']={'angle':38,'gap':14,'length':74};b['label'].update(text='',offset=[98,83]);b['note']='exits.json: second arrow to the shared label of z3x2 (rid:z3x4>z3y3)'
d['labels'].append(b)
json.dump(d,open('out/labels.json','w'),indent=1)
L['z3x6']['label']['offset'][1]=105
d['labels'].append({"id":"elevator","type":"building","anchor":{"map":[966,868]},"label":{"text":"Elevator","offset":[-6,-125],"align":"center"},"leader":{"points":[],"shape":"straight","start":"dot"},"note":"brief: the handoff \"lift\" asks for the label Elevator; the game map prints none. Above the plank bridge, as there is no free land nearer that keeps clear of the grid line y=832"})
json.dump(d,open('out/labels.json','w'),indent=1)
