import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {}
d.setdefault('format','remapster-review-delta/1');d.setdefault('summary','');d.setdefault('notes',{});d.setdefault('coverage',{});d.setdefault('new',[]);d.setdefault('changes',[])
u=json.load(sys.stdin)
d['coverage'].update(u.get('coverage',{}));d['new']+=u.get('new',[])
if 'summary' in u:d['summary']=u['summary']
json.dump(d,open(p,'w'),indent=1)
