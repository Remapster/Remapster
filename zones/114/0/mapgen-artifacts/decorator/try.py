import json,subprocess,re,copy
p='out/labels.json'; base=open(p).read()
try:
  for att in (None,'top','bottom','left','right','center','middle','none'):
   for sh in ('straight','elbow','curve'):
    for pts in ([[10,-32]],[]):
     d=json.loads(base)
     l=[x for x in d['labels'] if x['id'].endswith('z36a')][0]
     l['leader']={'points':pts,'shape':sh,'start':'none'}
     if att: l['leader']['attach']=att
     json.dump(d,open(p,'w'))
     r=subprocess.run(['./mgpy','svgq.py','labels','--full'],capture_output=True,text=True)
     b=(r.stdout+r.stderr).split('exit.zone_line:z36a  ')[-1].split('exit.zone_line:z36c  ')[0]
     print(att,sh,pts,[x.strip() for x in b.splitlines() if x.strip().startswith('leader')] or (r.stdout+r.stderr)[-200:])
finally: open(p,'w').write(base)
