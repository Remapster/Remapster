import json,sys
p='out/labels.json'; d=json.load(open(p))
l=next(x for x in d['labels'] if x['id']=='exit.zone_line:z2v4')
l.pop('arrow',None)
l['anchor']={'map':[912,1147.64]}
l['label'].update(align='center',offset=[0,float(sys.argv[1])-1147.64],valign='middle')
l['note']='exits.json: the exit label compose generates (rid:z2v4>z6w1). gamemap: printed at (910, 1224). No arrow: feedback selbina-label'
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
