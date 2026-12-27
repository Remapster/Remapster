import json,math
P='out/labels.json'; d=json.load(open(P)); L={l['id'].split(':')[-1]:l for l in d['labels'] if l['type']=='exit'}
def ex(k,start=None,angle=0,length=84,at=(0,0),align='left',wrap=None,why=''):
    """start: px where the arrow begins (moves the anchor onto the road end), at: the text's point."""
    l=L[k]
    if start:
        l['anchor']['map']=list(start); l['arrow']={'angle':angle,'gap':0,'length':length}; l.pop('leader',None)
    a=l['anchor']['map']
    l['label'].update(offset=[round(at[0]-a[0],1),round(at[1]-a[1],1)],align=align,valign='middle')
    if wrap: l['label']['wrap']=wrap
    if why: l['note']=l['note'].split(' | ')[0]+' | '+why
    return l
def lead(k,anchor,at,align,points,attach):
    l=L[k]; l['anchor']['map']=list(anchor); l.pop('arrow',None)
    l['leader']={'points':[[x-anchor[0],y-anchor[1]] for x,y in points],'shape':'straight','start':'dot','attach':attach}
    l['label']['offset']=[at[0]-anchor[0],at[1]-anchor[1]]; l['label'].update(align=align,valign='middle')
    l['note']=l['note'].split(' | ')[0]+' | no room for the name on the sand beside the road, so it stands on the paper north of the cliffs with a leader'
ex('z3h0',(1441,984),90,84,(1497,1114),'center',500)
ex('z3h6',(1053,1328),0,84,(1162,1318),'left',500)
ex('z3ha',(1292,1168),15,40,(1358,1190),'left')
ex('z3hg',(1034,1172),45,30,(1064,1246),'left')
ex('z3h2',(1692,1024),12,45,(1768,1036),'left',230)
ex('z3h8',(1103,531),270,54,(1103,418),'center')
ex('z3h4',(1458,602),270,52,(1458,502),'center')
ex('z3hc',(504,1582),180,45,(436,1574),'right')
ex('z3hi',(840,1062),180,43,(775,1046),'right')
ex('z3ho',(424,1350),212,52,(350,1280),'right',220)
ex('z3hk',(1331,938),90,30,(1338,1039.5),'center',220)
lead('z3hm',(1072,731),(1035,492),'right',[(1000,690)],'bottom')
lead('z3he',(898,688),(900,548),'right',[(860,662)],'bottom')
import copy
N="exits.json: the name is that of %s, which compose lets several exits share | "
def extra(new,of,text,**k):
    l=copy.deepcopy(L[of]); [l.pop(x,None) for x in ('arrow','leader')]
    l['id']='exit.zone_line:'+new; l['label']={'text':text,'offset':[0,0],'align':'left','valign':'middle'}; l['note']=N%of; l.update(k); return l
hq=extra('z3hq','z3ho','',anchor={'map':[395,1212]},arrow={'angle':140,'gap':0,'length':30})
hs=extra('z3hs','z3he','',anchor={'map':[849,762]},leader={'points':[[-39,-34]],'shape':'straight','start':'dot','attach':'bottom'})
hs['label']['offset']=[810-849,551-762]
hu=extra('z3hu','z3he','Quicksand Caves',anchor={'map':[744,881]},leader={'points':[[-14,24]],'shape':'straight','start':'dot','attach':'right'})
hu['label'].update(offset=[565-744,915-881],align='right')
d['labels']=[l for l in d['labels'] if l['type']=='exit' and l['id'].split(':')[-1] not in('z3hq','z3hs','z3hu')]+[hq,hs,hu]+[
 {'id':'relief.revelation-rock','type':'relief_name','anchor':{'map':[978,870]},'label':{'text':'Revelation Rock','offset':[-10,-90],'align':'center','valign':'middle'},'note':'gamemap: printed at (978, 782)'},
 {'id':'region.scorchvale','type':'door','anchor':{'map':[592,1382]},'label':{'text':'Scorchvale','offset':[0,0],'align':'center','valign':'middle'},'note':'gamemap: printed at (638, 1375); one type smaller again than region, as the vale is only some 55 px high there and the cliffs would cross it'},
 {'id':'water.the-oasis-of-hubol','type':'water_name','anchor':{'map':[597,1173]},'label':{'text':'The Oasis\nof Hubol','offset':[-273,-143],'align':'center','valign':'middle'},'leader':{'points':[[-182,-125]],'shape':'straight','start':'dot','attach':'right'},'note':'gamemap: position and line breaks from water-names.json, printed at (324, 1030); the leader too is the game map\'s, as the name stands 270 px from the pond'}]
json.dump(d,open(P,'w'),indent=1,ensure_ascii=False)
