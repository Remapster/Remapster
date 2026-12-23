import json
B='out/'
p=B+'labels.json'; d=json.load(open(p)); L={l['id'].split(':')[-1]:l for l in d['labels']}
def fix(k,anchor,centre,gap,ln,pts,note):
    l=L[k]; l['anchor']['map']=list(anchor)
    l['label']['offset']=[round(centre[0]-anchor[0],1),round(centre[1]-anchor[1],1)]
    l['arrow'].update(gap=gap,length=ln); l['leader']={'points':pts,'shape':'straight','start':'dot'}; l['note']=l['note'].split('; ')[0]+'; '+note
N='not on the game map; on the nearest paper, with a leader from the tower and a short arrow at the stairway'
fix('z33g',(1008,1071),(980,752),34,26,[[-18,0]],N)
fix('z33e',(880,1200),(624,1166),39,26,[[-22,-17]],N)
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
