import json,sys
gap,length,dy=map(float,sys.argv[1:4])
p='out/labels.json'; d=json.load(open(p))
for l in d['labels']:
    if l['id']=='exit.zone_line:z3x6':
        l['anchor']['map']=[961,1207]
        l['arrow']={'angle':90,'gap':int(gap),'length':int(length)}
        l['label']['offset']=[0,int(dy)]
        l['note']="exits.json: the exit label compose generates (rid:z3x6>z3y5); feedback south-exit-arrow-off-terrace: arrow and name moved off the south terrace, onto the free land south of the tunnel at x 961"
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
