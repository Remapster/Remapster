import json,re
ids=['wall-td8cb5','wall-t2fd3c','wall-tdad63','wall-t100de','wall-tb3fdd']
p='out/drawing.svg'; L=open(p,encoding='utf-8').read().split('\n'); n=0
for i,l in enumerate(L):
    if any(f'id="{x}"' in l for x in ids):
        assert ' data-pit="1"' in l; L[i]=l.replace(' data-pit="1"',''); n+=1
assert n==5
open(p,'w',encoding='utf-8').write('\n'.join(L))
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8')); k=0
for e in h:
    if e['id']=='quadrangle-pits':
        k+=1; e['id']='quadrangle-openings'
        e['text']="The five openings between the walks of the Quadrangle (wall-td8cb5, wall-t2fd3c, wall-tdad63, wall-t100de, wall-tb3fdd) look out on the open sky. By the remark quadrangle-openings-sky they are no pits: closed lines with no mark and no floor inside, so the colour of the land outside shows in them, as on the game map. Add no fill. The top of a tall pillar, about 0.7 yalm under the court, stands in the north-east one at (1075-1095, 1058-1085); it is not drawn."
assert k==1
json.dump(h,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
