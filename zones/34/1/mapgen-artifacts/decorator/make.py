import json,subprocess
def add(g,*s): subprocess.run(['./mgpy','svgq.py','add',g,*s],check=True)
def ln(i,p): return f'<polyline id="{i}" class="rm-s-stair" data-layer="stairs" points="{p}"/>'
def fl(g,n,pos,v):
    for k,p in enumerate(pos,1): add(g,ln(f'stair-{n}-{k}', f'1019,{p} 1029,{p}' if v else f'{p},1019 {p},1029'))
#fl('north-corridor','n1',[883,888,893],True); #fl('north-corridor','n2',[909,914,919],True)
#fl('west-corridor','w1',[922,927,932],False); #fl('west-corridor','w2',[947,952,957],False)
#fl('east-corridor','e1',[1091,1096,1101],False); #fl('east-corridor','e2',[1116,1121,1126],False)
d=json.load(open('out/labels.json'))
for l in d['labels']:
    if l['id'].endswith('z0y0'):
        l['arrow']={'angle':90.0,'gap':100,'length':80}
        l['label'].update(offset=[0,198],valign='top')
        l['note']="gamemap: printed at (1032, 1277); arrow starts where the drawn way ends (E-05), name moved down to clear it"
    else:
        l['arrow']={'angle':270.0,'gap':134,'length':80}
        l['label'].update(offset=[0,-252],valign='bottom',wrap=480)
        l['note']="exits: rid:z0y6>z0z1, not on the game map; turned to the north, where the exit lies (brief: garden-exit-arrow)"
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False)
