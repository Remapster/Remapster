import json
f='out/labels.json';D=json.load(open(f))
L={l['id']:l for l in D['labels']}
def n(id,type,an,text,off,note,al='center',leader=None):
    L[id]={"id":id,"type":type,"anchor":{"map":an},"label":{"text":text,"offset":off,"align":al,"valign":"middle"},"note":note}
    if leader: L[id]["leader"]=leader
for w in json.load(open('water-names.json'))['labels']:
    w=dict(w); w['note']='zone: water-names.json, position given'; w['label'].setdefault('offset',[0,0]); L[w['id']]=w
dot=lambda s:{"points":[],"shape":"straight","start":"dot","attach":s}
n('tower.giwahb-name','building',[784,580],'Giwahb\nWatchtower',[-364,38],'gamemap: printed at (420, 640)',leader=dot('right'))
n('tower.ghuluf-name','building',[432,999],'Ghuluf\nWatchtower',[-192,-226],'gamemap: printed at (225, 1156); moved north of the tower, as the exit to Aydeewa Subterrane needs that bay',leader=dot('bottom'))
n('tower.judenah-name','building',[1402,1210],'Judenah\nSignal Tower',[290,72],'gamemap: printed at (1760, 1345); moved up a little, as Niuhe Bay has its given place there',leader=dot('left'))
n('relief.zfech-rise','relief_name',[930,965],'Zfech Rise',[21,12],'gamemap: printed at (930, 965)')
n('region.hazklah-islet','region',[1300,1640],'Hazklah Islet',[60,-142],'gamemap: printed at (1380, 1524)')
def ex(k,off,al,ar,va='middle'):
    e=L['exit.zone_line:'+k]; e['label'].update(offset=[round(off[0]-e['anchor']['map'][0]),round(off[1]-e['anchor']['map'][1])],align=al,valign=va); e['arrow'].update(ar)
import os
if os.path.exists('scratch/ex.json'):
    for a in json.load(open('scratch/ex.json')):
        if a[0]!='z1fm': ex(*a)
D['labels']=list(L.values()); json.dump(D,open(f,'w'),indent=1)
def lead(k,an,c,al,pts,att,why):
    e=L['exit.zone_line:'+k]; e.pop('arrow',None); w=e['note'].split('; moved')[0]
    e['anchor']={'map':an}; e['label'].update(offset=[c[0]-an[0],c[1]-an[1]],align='center',valign='middle')
    if al: e['label']['wrap']=al
    e['leader']={"points":pts,"shape":"straight","start":"dot","attach":att}; e['note']=w+'; moved out with a leader: '+why
W='walls stand on all sides of the tunnel, so the name fits nowhere at its end'
lead('z1f8',[1120,783],[1090,641],None,[],'bottom',W)
lead('z1fa',[848,866],[862,921],None,[],'top',W); L['exit.zone_line:z1fa'].update(type='door'); L['exit.zone_line:z1fa'].pop('style',None); L['exit.zone_line:z1fa']['label']['text']='Aydeewa\nSubterrane'
lead('z1f0',[1421,1187],[1700,1146],None,[],'left',W)
lead('z1f2',[1135,1246],[1318,1444],500,[],'top',W)
lead('z1fq',[680,1550],[506,1654],None,[[-32,36],[-120,36]],'top',W)
lead('z1f4',[926,1327.5],[734,1313.5],None,[],'right','small type and wrapped, as nothing larger fits between the ledges; the leaders to the other four tunnels are leader.* in decor.svg')
e=L['exit.zone_line:z1f4']; e['type']='door'; e.pop('style',None); e['label']['text']='Aydeewa\nSubterrane'
e=L['exit.zone_line:z1fm']; e['anchor']={'map':[1328,704]}; e['label']['offset']=[38,-78]; e['arrow'].update(angle=270,gap=40,length=84)
D['labels']=list(L.values()); json.dump(D,open(f,'w'),indent=1)
