import json,sys
p='out/labels.json'; d=json.load(open(p))
L={l['id'].split(':')[-1]:l for l in d['labels']}
def put(k,anchor,mid,lead=None,align=None,attach=None,text=None):
    l=L[k]; l['anchor']['map']=anchor; l['label']['offset']=[mid[0]-anchor[0],mid[1]-anchor[1]]
    if align: l['label']['align']=align
    if text: l['label']['text']=text
    if lead is not None:
        l.pop('arrow',None)
        l['leader']={'points':[[a-anchor[0],b-anchor[1]] for a,b in lead],'shape':'straight','start':'none','attach':attach}
put('z366',[1276,838],[1367,760])
put('z36a',[1012,1040],[1188,1020],[[990.7,998]],'right','left','Quicksand\nCaves')
put('z36c',[976,1074],[945,1036],[],'right','right')
put('z368',[979,1236],[1040,1410],[[1030,1382.7]],None,'top')
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
