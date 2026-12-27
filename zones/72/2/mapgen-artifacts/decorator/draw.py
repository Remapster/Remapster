import subprocess
def add(a,x):
    r=subprocess.run(['./mgpy','svgq.py','add',a,x],capture_output=True,text=True);print(r.stdout.strip()[:200],r.stderr.strip()[:300])
for n,cx,cy in(('north',1024,923),('west',982,950),('east',1066,950)):
    a='great-hall'
    add(a,f'<rect id="basin-{n}" data-layer="landmarks" class="rm-f-paper rm-s-building" x="{cx-10}" y="{cy-10}" width="20" height="20"/>')
    add(a,f'<circle id="basin-{n}-water" data-layer="landmarks" class="rm-f-pond rm-s-water_edge" cx="{cx}" cy="{cy}" r="6"/>')
for n,cx,cy in(('nw',1005,974),('ne',1043,974),('sw',1005,1010),('se',1043,1010)):
    add('great-hall',f'<circle id="column-{n}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{cx}" cy="{cy}" r="6"/>')
for i,y in enumerate(range(1110,1131,4),1):
    add('south-stairs',f'<line id="stair-south-{i}" data-layer="stairs" class="rm-s-stair" x1="1018" y1="{y}" x2="1030" y2="{y}"/>')
