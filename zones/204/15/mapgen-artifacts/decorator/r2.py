import re,json
p='out/decor.svg'; s=open(p).read()
ids=re.findall(r'id="(pillar\.[^"]+)"',s)
s=re.sub(r'<circle id="pillar\.[^>]*/>\n','',s); open(p,'w').write(s)
p='scratch/draw.py'; d=open(p).read()
d=re.sub(r"\+\[pil\('hall.*?enumerate\(hall\)\]",'',d); d=re.sub(r"add\('southwest'.*\n",'',d); open(p,'w').write(d)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='pillars']; json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F006","reply":"fixed","text":"Took out all twelve pillar circles. The game map shows none, and the zone's maps should have one level of detail.","changed":ids}],open('out/replies.json','w'),indent=1)
p='out/report.md'; r=open(p).read()
r=r.replace('round r1','round r2').replace('No feedback and no findings were open for the decorator.','No feedback was given. One finding was open for the decorator: F006.')
a=r.index('## This round'); b=r.index('## Drawn')
r=r[:a]+'## This round\n- **F006**, fixed: the twelve pillar circles are gone. The game map shows none, and the zone\'s maps should have one level of detail.\n\n'+r[b:]
r=re.sub(r'- \*\*Pillars\*\*.*\n','',r); r=re.sub(r'- The pillars may.*\n','',r); open(p,'w').write(r)
print(len(ids),ids)
