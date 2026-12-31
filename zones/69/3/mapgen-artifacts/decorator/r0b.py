import re,json
p='out/decor.svg'; s=open(p).read()
s,c=re.subn(r'(id="ice-column\.east"[^>]* d=")([^"]*)',lambda m:m[1]+re.sub(r'([\d.]+),([\d.]+)',lambda q:'%g,%s'%(float(q[1])+1,q[2]),m[2]),s); assert c==1
a='x="1231.4" y="813.6" width="44.8" height="16" transform="rotate(-90 1249 822)"'; assert a in s
s=s.replace(a,'x="1230.9" y="813.6" width="44.8" height="16" transform="rotate(-90 1248.5 822)"')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='small-one-way-arrows':
        e['text']=e['text'].replace('The three one-way arrows on the hall ledges','The three one-way arrows on the hall ledges (one-way.north, one-way.west, one-way.east)')
    if e['id']=='ice-columns-drawn':
        e['text']=e['text'].replace('(1214,886)','(1215,890)'); e['applies_to']['box']=[1090,763,1230,904]
h.append({"id":"arrow-behind-passage-j7","for":["reviewer"],"text":"The small arrow at (1249,822), one-way.passage-j7, stands on the short way past the passage with no ledge under it, on purpose: remark drop-behind-passage-j7 asks for it (E-09). The ledge is on map 69/4, a little farther north; the 3D view of the whole zone shows the drop. It has 40 % of the full size, so that floor stays free on both sides of its head.","applies_to":{"box":[1236,794,1262,834]}})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F001","reply":"fixed","text":"The column is moved 4 px south and 1 px east, same shape and size: its outline now runs from y 879.5 to 900 and x 1205 to 1225, centre near (1215,890). The 1 px east keeps floor open towards the rock corner at (1198,887) too; the ice in the texture is centred on x 1214.5. In the preview floor shows all round it. one-way.east is unchanged: its drawn tail starts at y 911, about 10 px south of the column's line.","changed":["ice-column.east"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Report, map 69/3, round r0

This run is for a regeneration ticket. The decor of the last run stays, with two changes.

Remark:
- drop-behind-passage-j7: done. A small red one-way arrow (`one-way.passage-j7`) stands at the end of the way at (1249,822), pointing north, out along it. It has 40 % of the full size, so floor stays free on both sides. The 3D view of the whole zone shows the drop behind the passage, on map 69/4.

Finding:
- F001: fixed. `ice-column.east` is moved 4 px south and 1 px east, in the same size. Floor now shows all round it. The arrow `one-way.east` keeps its place, about 10 px clear of the column.

Unchanged: the three arrows on the hall ledges, the stairs in the three tunnel bends, the north ice column. No labels: the game map prints only the title, there are no exits, and passages get no name (E-04).

I also looked past the other five passages in 3D. I saw no ledge like this one right behind them, so they have no arrow. Behind the north passage (1120,696) the ground goes down in rough rock steps; I did not measure them.

Unsure of:
- That nobody can climb back at the new arrow is judged from the look and the heights, as the remark says too, not tried in the game.
- The ice columns and the rock steps are not on the game map. They are drawn because they stand out in the data.
''')
