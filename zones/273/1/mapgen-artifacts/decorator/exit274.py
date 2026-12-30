import json
p='out/labels.json'; d=json.load(open(p))
e=[l for l in d['labels'] if l['id']=='exit.zone_list:274'][0]
e['anchor']['map']=[438,1047]
e['arrow']={'angle':142,'gap':14,'length':84}
e['label']['offset']=[-120,101]
e['note']="brief: named in the list of exits, set by hand at (465, 1024), no zone line. The game map prints no name here. Moved from (429, 993) to the carved front in D-8 (remark outer-rakaznar-exit-place). The arrow starts at the end of the drawn way."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
