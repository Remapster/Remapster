import json,re
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='gate-sides-not-dashed']
json.dump(h,open(p,'w'),indent=1); print([e['id'] for e in h])
p='out/report.md'; s=open(p).read()
s=s.replace('decorator, r1','decorator, r2')
s=re.sub(r'## Findings\n.*?\n\n','## Findings\nNone is open for me. F002 (the gate bars) is settled, and the cartographer has since had the sides of the way past both gates dashed. In r2 I changed nothing on the map.\n\n',s,flags=re.S)
open(p,'w').write(s); print(s[:500])
