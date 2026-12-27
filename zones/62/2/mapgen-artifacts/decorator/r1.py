import json,re
s=open('out/decor.svg').read()
s=re.sub(r'(id="cauldron"[^>]*?)cy="1069" r="8"',r'\1cy="1068" r="5"',s)
s=re.sub(r'(id="cauldron.inner"[^>]*?)cy="1069" r="4"',r'\1cy="1068" r="2"',s)
open('out/decor.svg','w').write(s)
d=json.load(open('out/labels.json'))
l=[x for x in d['labels'] if x['id'].endswith('z1qk')][0]
l['anchor']={'map':[608,873]};l['arrow']={'angle':90,'gap':0,'length':16}
l['label'].update(offset=[-34,12],align='right',valign='middle')
l['note']='gamemap: printed at (430, 1022), once for the three exits; beside the arrow, as the lower cave leaves no room below it (F004); exits.json: the exit label compose generates (rid:z1qk>z1pd)'
json.dump(d,open('out/labels.json','w'),indent=2)
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('high-tunnel-stub','two-small-pools')]
json.dump(h,open('out/handoff.json','w'),indent=2)
