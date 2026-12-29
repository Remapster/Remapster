import re,json,subprocess
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<(path|circle) id="teleporter-[^>]*/>\n?','',s); open(p,'w').write(s)
def add(a,e):
    r=subprocess.run(['./mgpy','svgq.py','add',a,e],capture_output=True,text=True); print(r.returncode,(r.stdout+r.stderr).strip())
L='data-layer="landmarks"'; tel=[]; col=[]
for n,x,y,a in (('nw',832,960,'northwest-halls'),('ne',1088,960,'northeast-halls'),('sw',832,1216,'southwest-halls'),('se',1088,1216,'southeast-halls')):
    e=f'<rect id="teleporter-{n}-base" {L} class="rm-f-paper rm-s-building" x="{x-10}" y="{y-10}" width="20" height="20"/><circle id="teleporter-{n}-pad" {L} class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="5"/>'
    tel+=[f'teleporter-{n}-base',f'teleporter-{n}-pad']
    for i,(u,v) in enumerate(((-8,-8),(8,-8),(8,8),(-8,8)),1):
        e+=f'<circle id="teleporter-{n}-post-{i}" {L} class="rm-f-ink" cx="{x+u}" cy="{y+v}" r="3"/>'; tel.append(f'teleporter-{n}-post-{i}')
    add(a,e)
W=[(896,896),(896,1024),(1024,1024),(1152,1024),(768,1152),(896,1152),(1024,1152),(1024,1280)]
P=[(1024,896),(768,1024),(1152,1152),(896,1280)]
for r,l in ((6,W),(4,P)):
    for x,y in l:
        a=('north' if y<1088 else 'south')+('west' if x<960 else 'east')+'-halls'
        i=f'column-{x}-{y}'; col.append(i)
        add(a,f'<circle id="{i}" {L} class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="{r}"/>')
json.dump([
 {"id":"F002","reply":"fixed","text":"All four platforms are now the high kind as the finding describes it for 74/5: a 20 by 20 px square, a circle of r 5 and four ink dots of r 3 at the corners. I followed the text, as 74/5 itself is not in my folder.","changed":tel},
 {"id":"F003","reply":"fixed","text":"The eight wide columns are circles of r 6, the four plain ones circles of r 4, all rm-f-paper rm-s-decoration. The cartographer's octagons are gone from the drawing, so nothing is drawn twice.","changed":col}],open('out/replies.json','w'),indent=1)
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in ('teleporters-added','column-bases')]
h+=[{"id":"teleporters-added","for":["reviewer"],"text":"The four teleporters at (832, 960), (1088, 960), (832, 1216) and (1088, 1216) are drawn though the game map leaves them out, in the drawing F002 asks for: square, disc and four posts. The blue round is no water.","applies_to":{"box":[800,928,1120,1248]}},
 {"id":"columns-added","for":["reviewer"],"text":"The columns in the middle of twelve halls are drawn as F003 asks, though the game map leaves them out: r 6 for the eight on a wide round base, r 4 for the four plain ones. The four halls without a circle, at (768, 896), (1152, 896), (768, 1280) and (1152, 1280), have no column in the middle.","applies_to":{"box":[736,864,1184,1312]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 74/1, round r1

There were no remarks. Both findings are fixed.

- **F002**: the four teleporters are now a square with a disc and four round posts, the drawing the finding gives for 74/5.
- **F003**: the columns in the middle of twelve halls are drawn: eight wide ones (r 6) and four plain ones (r 4).
- **Stairs**: 14 flights as in r0. The new door necks in the north corridor touch none of them.
- **Water and labels**: none. The game map names nothing inside the map, and there are no exits.

## Unsure

- The platforms follow the text of F002; 74/5 is not in this folder, so the two were not compared.
- Whether the teleporters should have a name. The brief has only marker names, so none is given.
- The preview of r0 shaded the north end of the north corridor darker, with an edge at about y = 888. It is not in the decor; it may be the height shading of compose.
''')
