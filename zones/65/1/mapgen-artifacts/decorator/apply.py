import re,json,subprocess
out=subprocess.run(['./mgpy','scratch/fit.py'],capture_output=True,text=True).stdout
s=open('out/decor.svg').read()
n=0
for u in re.findall(r'<use .*/>',out):
  i=re.search(r'id="([^"]+)"',u)[1]
  s,k=re.subn(r'<use id="'+re.escape(i)+r'"[^>]*/>',lambda m:u,s);n+=k
s,k=re.subn(r'<use id="arrive\.b4"[^>]*/>\n?','',s)
print(n,k)
open('out/decor.svg','w').write(s)
t=open('out/labels.json').read();d=json.loads(t)
for l in d['labels']:
  if l['id']=='exit.zone_line:z1t8':
    l['arrow']={'angle':270.0,'gap':40,'length':84}
    l['label']['offset']=[0,-142]
    l['note']='exits: exits.json, zone line z1t8 to Bhaflau Thickets; the game map does not draw this end of the tunnel. feedback: b4-exit-arrow-back: an ordinary exit, with its brown arrow and the name above the head'
    items=sorted(l.items());l.clear();l.update(items)
open('out/labels.json','w').write(json.dumps(d,indent=2,ensure_ascii=False)+('\n' if t.endswith('\n') else ''))
