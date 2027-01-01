import re,subprocess
b=open('brief.md',encoding='utf8').read()
b=b[b.index('- **shut-gates** '):]; b=b[:b.index('The doors _2j9')]
for g,d in re.findall(r'(_2j\d) \([A-Z]-\d+\): (.*?Z M.*?Z)',b):
    grp='fort' if g in('_2j0','_2j1') else 'fields'
    for n,p in enumerate(re.findall(r'M[^Z]*Z',d),1):
        e=f'<path id="gate.{g[1:]}.{n}" data-layer="decorations" class="rm-f-ink" d="{p}"/>'
        r=subprocess.run(['./mgpy','svgq.py','add',grp,e],capture_output=True,text=True); print(g,r.returncode,(r.stdout+r.stderr).strip()[-120:])
