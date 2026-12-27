import json,os,sys
# stdin: json {coverage:{}, new:[]}
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
x=json.load(sys.stdin)
d['coverage'].update(x.get('coverage',{})); 
t={f['title']:f for f in d['new']}
for f in x.get('new',[]): t[f['title']]=f
for k in x.get('drop',[]): t.pop(k)
d['new']=list(t.values())
ch={c['id']:c for c in d['changes']}
ch.update({c['id']:c for c in x.get('changes',[])}); d['changes']=list(ch.values())
if 'summary' in x: d['summary']=x['summary']
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d['coverage']),len(d['new']))
