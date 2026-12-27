import json
for m in range(1,5):
  print('=====',m)
  for n in ('labels','exits'):
    d=json.load(open(f'maps/{m}/{n}.json'))
    print('--',n,{k:v for k,v in d.items() if not isinstance(v,list)})
    for l in d.get('labels',d.get('exits',[])) if isinstance(d,dict) else d:
      print(l.get('type'),l.get('style'),l.get('id'),l.get('anchor'),l.get('angle'),l.get('arrow'),(l.get('label')or{}).get('text') or l.get('text'),l.get('link'),'|',l.get('note'))
