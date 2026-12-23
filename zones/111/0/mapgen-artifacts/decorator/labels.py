import json
p='out/labels.json'
d=json.load(open(p)); L={l['id'].split(':')[-1]:l for l in d['labels']}
def put(k,cx,cy,gap,ln,why,anchor=None,wrap=None,leader=None):
    l=L[k]
    if anchor: l['anchor']['map']=list(anchor)
    x,y=l['anchor']['map']
    l['label'].update(align='center',valign='middle',offset=[round(cx-x,1),round(cy-y,1)])
    if wrap: l['label']['wrap']=wrap
    l['arrow'].update(gap=gap,length=ln)
    if leader: l['leader']=leader
    else: l.pop('leader',None)
    l['note']=l['note'].split('; ')[0]+'; '+why
put('z332',437,783,18,84,'gamemap: printed at (437, 783); anchor moved to the drawn end of the road',(705,784))
put('z334',1064,1676,14,34,'gamemap: printed at (1078, 1667); wrapped on two lines as there, anchor moved to the drawn end of the tunnel',(1039,1584),wrap=200)
put('z330',276,1318,14,62,'not on the game map; west of the tunnel end, between two grid lines',(557,1324))
put('z336',1248,396,76,36,'not on the game map; north of the gate tunnel, between two grid lines')
S='not on the game map; '
put('z33i',622,886,20,34,S+'on the paper beside the west tower, no room inside the floor')
put('z33e',624,1166,22,116,S+'on the nearest paper west of the tower; the arrow is longer, to reach it')
put('z33a',963,1405,20,16,S+'on the paper under the south tower, beside the tunnel')
put('z33c',1158,769.5,26,26,S+'on the paper north of the tower')
put('z33g',980,752,6,226,S+'on the nearest paper north of the tower; the arrow is longer, to reach it'+'; anchor 18 px west, so that the arrow does not run along a cliff line',(990,1055))
put('z338',1500,898,55,34,S+'no free place on paper near the tower; over the sea, with a leader; anchor moved to the side of the tower',(1250,1036),leader={'points':[],'shape':'straight','start':'dot'})
d['labels']=[l for l in d['labels'] if l['id']!='sea.shumeyo']
d['labels'].append({'id':'sea.shumeyo','type':'water_name','style':'label.sea','anchor':{'map':[1670,1024]},
 'label':{'text':'SEA\nOF\nSHUMEYO','offset':[0,0],'align':'center','valign':'middle'},
 'note':'gamemap: printed at (1664, 1003), on three lines; 21 px lower so that no grid line runs through it'})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
