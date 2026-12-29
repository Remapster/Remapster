import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='tower-necks']
json.dump(h,open('out/handoff.json','w'),indent=1)
s=open('out/report.md').read()
s=s.replace('round r0','rounds r0 and r1')
i=s.index('- A pale strip'); s=s[:i]+'''
**Round r1**
- The cartographer ended the laid floor at the tower doors, so the handoff tower-necks is settled and taken out.
- About 4 px of that floor still showed past the gold. The inner circle of each of the five towers moved 4 px toward its court and now ends at the door line.
- The paved platforms and the paler terrace corners needed nothing from the decor. The names are unchanged.
'''
open('out/report.md','w').write(s)
