import json
t=open('out/drawing.svg').read()
import re
old=re.search(r'<path id="floor-2"[^>]*/>\n',t).group(0)
d=re.search(r' d="[^"]*"',old).group(0)
new='<path id="floor-2" data-layer="floor-L0" class="rm-f-floor_field"%s/>\n'%d
new+='<path id="wall-67" data-layer="walls" class="rm-s-wall" data-unreached="1" d="M576,1366 L561,1359 L550,1350 L536,1346"/>\n'
new+='<path id="wall-68" data-layer="walls" class="rm-s-wall" data-unreached="1" d="M576,1387 L562,1391 L558,1388 L536,1385"/>\n'
t=t.replace(old,'')
i=t.index('<g id="fortifications"'); j=t.index('>\n',i)+2
t=t[:j]+new+t[j:]
open('out/drawing.svg','w').write(t)
H=json.load(open('out/handoff.json'))
H=[h for h in H if h['id']!='ledge-4']
for h in H:
    if h['id']=='palisade-e11': h['text']="The west exit of the original is gone: a palisade (wall-60) shuts it. The floor behind (floor-2) stays because the game map draws it, as plain floor with its sides (wall-67, wall-68) at half opacity. It ends open at x 536. It needs no exit label or arrow."
    if h['id']=='palisades-free':
        h['text']="Palisades that bar part of a way: wall-61 (J-8), wall-62 (I-6), wall-63 and wall-64 (I-9), wall-65 (I-7), wall-66 (G-6). Loose ends of wall-61, wall-62, wall-63 and wall-66 are where people walk round."; h['applies_to']['box']=[900,726,1268,1230]
    if h['id']=='platforms': h['text']=h['text'].replace('(also those in G-6, G-9 and J-10)','(also those in G-9 and J-10)')
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"ledge-4 is removed. The floor is open from the rock wall to the lake shore, and reach finds exit z2a0 reachable.","changed":["ledge-4"]},
{"id":"F003","reply":"fixed","text":"The palisade is drawn as a built wall along the boards and through the platform, from (911, 825) to (921, 836), open at both ends.","changed":["wall-66"]},
{"id":"F004","reply":"fixed","text":"compose ignores the mark on a way past an exit, so floor-2 is now plain floor with the same shape, and its two sides are walls with data-unreached.","changed":["floor-2","wall-67","wall-68"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("- `ledge-4` (G-6), from the original, walls off the way to East Ronfaure, but the heights show no drop there. I left it.\n","")
r=r.replace("short fences: about 10 px each","shortest fences: about 10 px each")
r+="""
# Round r1
- F001: `ledge-4` is gone, so the way to East Ronfaure is open.
- F003: the palisade at G-6 is drawn (`wall-66`), with both ends open.
- F004: the shut way at E-11 is plain floor now, with its sides at half opacity (`wall-67`, `wall-68`).
"""
open('out/report.md','w').write(r)
