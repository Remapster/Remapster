import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='north-west-water']
open(p,'w').write('[\n '+',\n '.join(json.dumps(e) for e in h)+'\n]\n')
json.dump([{"id":"F001","reply":"fixed","text":"The pond and its edge are out. The way to 86/4 is plain floor at its full width, as on the game map; the cartographer closed the gap in the floor. The west and the east pool stay.","changed":["pond-north-west","pond-north-west-edge"]}],open('out/replies.json','w'),indent=1)
