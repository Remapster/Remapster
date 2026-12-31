import re,subprocess
src=open('drawing.svg').read()
area=None
for l in src.splitlines():
    m=re.search(r'<g id="([^"]+)"',l)
    if m: area=m[1]
    m=re.search(r'id="wall-(\d+)".*? d="([^"]+)"',l)
    if m and 32<=int(m[1])<=42:
        s=f'<path id="pond-{m[1]}" data-layer="water" class="rm-f-pond" d="{m[2]}"/>'
        r=subprocess.run(['./mgpy','svgq.py','add',area,s],capture_output=True,text=True);print(area,m[1],r.stdout.strip()[-150:],r.stderr[-300:])
