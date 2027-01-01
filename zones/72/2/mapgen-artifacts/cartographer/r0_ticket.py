import json
p='out/drawing.svg'; s=open(p).read()
a='<path id="wall-t9f1eb" class="rm-s-wall_built" data-layer="walls"'
assert s.count(a)==1
open(p,'w').write(s.replace(a,a+' data-unreached="1"'))
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='north-ledge':
        e['text']="The line along y 932 and round the platform of the northern basin is a ledge, a sheer drop of about 4.4 yalms that the game map does not draw. An unseen wall runs along it and nobody can drop here, so it gets no red arrow (ticket-2026-12-31). The ledge keeps its full strength."
    if e['id']=='north-end-island':
        e['text']="The low terrace under the arches is out of reach: an unseen wall stands on its edge. Its outer wall, wall-t9f1eb, is pale on purpose (data-unreached, F-03, Z-01, ticket-2026-12-31). The ledge, the hall's walls, the floor and the outlines of the two columns on it keep their full strength, as the remark names the outer walls only."
        e['for']=['decorator','reviewer']
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Report, map 72/2, round r0 (ticket of 2026-12-31)

- ticket-2026-12-31: done. The outer wall of the low terrace beyond the hall (H-7, wall-t9f1eb) has data-unreached="1", so compose draws it pale. No line was moved. The ledge, the walls of the hall and the floor are as they were.
- The handoff no longer asks for a red arrow at the ledge: it says that nobody can drop there.

Still so from the last run:
- Left out on purpose: column nooks and shallow wall niches (W-07), and everything outside the arches.
- Differs from the game map: a ledge at the north drop, true doorway widths, and the south stairs behind the south door.
- No shading heights were set.

Unsure:
- The two small columns on the terrace (wall-tde62f, wall-t62f72) keep full lines, as the remark names the outer walls only. F-03 by itself would make them pale too. The other maps of the zone are not in this folder, so I could not see how they have them.
- Whether players can open the south door. The data has walkable floor behind it, so the corridor is drawn at full strength.
''')
