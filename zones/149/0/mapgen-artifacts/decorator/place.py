import json
p='out/labels.json';D=json.load(open(p));B={l['id']:l for l in D['labels']}
def S(i,cx,cy,al='center',leader=None,arrow=None,why=None):
    l=B[i];x,y=l['anchor']['map'];l['label'].update(offset=[round(cx-x,1),round(cy-y,1)],align=al,valign='middle')
    l.pop('leader',None)
    if leader is not None:l['leader']=dict(shape='straight',start='dot',**leader)
    if arrow:l['arrow'].update(gap=arrow[0],length=arrow[1])
    elif i.startswith('exit'): l.pop('arrow',None)
    if why:l['note']=l['note'].split('; ')[0]+'; '+why
E='exit.zone_line:'
S(E+'z450',1341,664,arrow=(46,80))
S(E+'z452',1495,804,arrow=(20,44),why='above its arrow: a way of the fort lies west of it')
far='no room beside the exit inside the fort, so it stands outside with a leader and no arrow'
S(E+'z456',1036,612,leader={'points':[[106,-318]]},why=far)
S(E+'z454',1440,1384,leader={},why=far)
S(E+'z45a',1362,1500,leader={},why=far)
S(E+'z458',880,1440,arrow=(20,56),why='left of its arrow, clear of the abbey leader')
S('water.pechune',1125,686)
S('building.abbey',1340,1562,leader={})
S('door.elevator',866,1100,leader={})
S('place.devils-finger',1645,1060,al='left',leader={})
B['building.abbey']['leader']['attach']='left';B[E+'z45a']['leader']['attach']='left';B[E+'z456']['leader']['attach']='bottom'
json.dump(D,open(p,'w'),indent=1,ensure_ascii=False)
