import re,subprocess
d=open('drawing.svg').read()
for w in (9,20,21,29,40,41,54,55,60,86):
    m=re.search(r'<path id="wall-%d"[^>]* d="([^"]+)"'%w,d)
    g=re.findall(r'<g id="([^"]+)"',d[:m.start()])[-1]
    assert m[1].endswith('Z')
    p=subprocess.run(['./mgpy','svgq.py','add',g,f'<path id="pond-{w}" data-layer="water" class="rm-f-pond" d="{m[1]}"/>'],capture_output=True,text=True)
    print(g,p.returncode,p.stdout.strip()[:200],p.stderr.strip())
