import json,sys,pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'out/review-delta.json'
d=json.loads(p.read_text()) if p.exists() else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
a=json.load(sys.stdin)
d['coverage'].update(a.get('coverage',{})); d['new']+=a.get('new',[])
d['changes']+=a.get('changes',[])
if 'summary' in a: d['summary']=a['summary']
p.write_text(json.dumps(d,indent=1,ensure_ascii=False)); print(len(d['coverage']),len(d['new']))
