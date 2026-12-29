import json
for r in ('reviewer','decorator'):
  for x in json.load(open(r+'.feedback.json'))['remarks']:
    if r=='reviewer' or x['id'] in('tor-fine-lines','tor-cliff-tone','tor-ledges-apart'):
      print(r,x['id'],{k:v for k,v in x.items() if k not in('text','why','id')},x['text'],'| WHY',x.get('why'),'\n')
