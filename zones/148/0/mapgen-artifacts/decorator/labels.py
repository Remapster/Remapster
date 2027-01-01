import json
p='out/labels.json';d=json.load(open(p))
d['labels']=[l for l in d['labels'] if l['id']!='exit.zone_line:z440']
for l in d['labels']:
    if l['id']=='exit.zone_line:z442':
        l['arrow']={'angle':90,'gap':10,'length':56}
        l['label']={'align':'center','offset':[0,96],'text':'Beadeaux','valign':'middle','wrap':320}
        l['note']='exits.json: the exit label compose generates (rid:z440>z433, z442>z435); moved to z442 alone, at the end of its drawn road, as people only arrive at z440 (E-09, F007)'
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')
