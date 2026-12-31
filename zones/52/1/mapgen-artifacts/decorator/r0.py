import re,json
p='out/decor.svg'; s=open(p).read()
s=s.replace('data-tree="tree"','data-tree="bush"')
def swap(s,prefix,new):
    lines=s.split('\n'); out=[]; done=False
    for l in lines:
        if f'<path id="{prefix}.' in l:
            if not done: out.append(new); done=True
            continue
        out.append(l)
    assert done,prefix
    return '\n'.join(out)
u=lambda i,h,x,y,w,hh:f'<use id="{i}" data-layer="landmarks" href="#rm-{h}" x="{x}" y="{y}" width="{w}" height="{hh}"/>'
s=swap(s,'ulhaba',u('ulhaba','tower-aht-urhgan',1117,784,54,120))
s=swap(s,'ahmibi',u('ahmibi','watchtower-aht-urhgan',759,1115,46,51))
s=swap(s,'east-tower',u('east-tower','watchtower-whitegate',1244,1081,40,40))
open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p))
for l in d['labels']:
    if l['id']=='exit.zone_line:z1gg':
        l['anchor']={'map':[816,768]}; l.pop('arrow',None)
        l['label']={'text':'Alzadaal\nUndersea Ruins','offset':[-226,0],'align':'right','valign':'middle'}
        l['leader']={'points':[],'shape':'straight','start':'dot'}
        l['note']='exits.json: the exit label compose generates (rid:z1gg>z20b); not on the game map; placed as feedback alzadaal-name-at-cave-mouth asks'
d['labels']=[l for l in d['labels'] if l['id']!='exit.whitegate']
d['labels'].append({'id':'exit.whitegate','type':'exit','style':'label.exit','link':{'zone':50},'anchor':{'map':[1264,1136]},
 'label':{'text':'Aht Urhgan\nWhitegate','offset':[271,-368],'align':'left','valign':'middle'},
 'leader':{'points':[[76,0],[251,-175],[251,-368]],'shape':'straight','start':'dot'},
 'note':'feedback: whitegate-exit; the way to zone 50 through the door _1g0 of the east watchtower'})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
