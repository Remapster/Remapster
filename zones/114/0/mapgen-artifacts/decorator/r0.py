import json
p='out/labels.json'; d=json.load(open(p))
L={l['id'].split(':')[-1]:l for l in d['labels']}
a=L['z36a']; a['leader']['points']=[[-21.4,-55]]; a['leader']['attach']='left'
n=L['z362']; n['anchor']['map']=[1149,677]; n['arrow'].update(angle=270,length=84); n['label']['offset']=[51,-165]
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
