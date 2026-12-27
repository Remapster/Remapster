import subprocess,sys
def add(area,s):
    r=subprocess.run(['./mgpy','svgq.py','add',area,s],capture_output=True,text=True);print((r.stdout+r.stderr).strip()[:300])
A=[('crossings',i,x,y,r) for i,x,y,r in [
 ('nw',772,1019,265),('n',900,1019,265),('ne',1028,1019,265),
 ('sw',767,1151,95),('s',895,1151,95),('se',1023,1151,95)]]
A+=[('west-tunnel','west',639,1287,98),('north-caves','passage',1515,1009,252)]
for a,i,x,y,r in A:
    add(a,f'<use id="drop-{i}" data-layer="decorations" href="#rm-one-way" x="{x-44}" y="{y-21}" width="112" height="40" transform="rotate({r} {x} {y})"/>')
M=[(957,1371,6),(928,1381,5),(936,1384,6),(965,1395,7),(975,1389,7),(999,1371,6),(1010,1371,6),(1001,1396,7),(1042,1390,7),(976,1417,7),(1000,1430,6),(1003,1440,6)]
for n,(x,y,r) in enumerate(M,1):
    add('hall',f'<circle id="mound-{n}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="{r}"/>')
for n,(x,y,r) in enumerate([(1453,985,6),(1465,960,6),(1478,947,6)],13):
    add('north-caves',f'<circle id="mound-{n}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="{r}"/>')
