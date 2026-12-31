import re,subprocess
g=None
for l in open('drawing.svg'):
    m=re.match(r'<g id="([^"]+)"',l)
    if m: g=m[1]
    m=re.match(r'<path id="wall-(\d+)" .* d="([^"]+ Z)"/>',l)
    if m and int(m[1])<=14:
        s=f'<path id="water.pond-{m[1]}" data-layer="water" class="rm-f-pond" d="{m[2]}"/>'
        print(g,m[1],subprocess.run(['./mgpy','svgq.py','add',g,s],capture_output=True,text=True))
