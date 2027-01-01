import json
p='out/drawing.svg'; s=open(p).read()
a='<path id="floor-t00eff"'
assert s.count(a)==1 and 'wall-911' not in s and 'wall-912' not in s
new=''.join(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>\n' for i,d in
 (("wall-911","M986,1024 L998,1024"),("wall-912","M1114,1088 L1126,1088")))
open(p,'w').write(s.replace(a,new+a))
p='out/handoff.json'; h=json.load(open(p))
g=[e for e in h if e['id']=='gates'][0]
g['for']=['decorator','reviewer']
g['applies_to']={"box":[984,1020,1128,1092]}
g['text']=("Fixed bars that never open stand across two corridors, at (992, 1024) and (1120, 1088). Each is drawn as one wall line from side wall to side wall, "
 "wall-911 and wall-912 (remark barred-gates, E-01). Meant: the floor runs on at full strength on both sides, as both sides are reached by the other ways. "
 "They are no doors: no opening, no gate symbol, no arrow. The walkable floor data runs through the bars; it does not know them.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F001","reply":"refused","text":"No wall ends with an opening: the remark barred-gates replaces that wish. The bars were tried in the game on 2026-12-31 and never open, so neither way is open. Each gate is now one wall line across the whole corridor (E-01): wall-911 from (986, 1024) to (998, 1024) and wall-912 from (1114, 1088) to (1126, 1088). The floor stays on both sides.","changed":["wall-911","wall-912"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Report, map 194/4, r0 (regeneration ticket)

- **Remark barred-gates**: done. The bars at H-8 (992, 1024) and I-9 (1120, 1088) are each one wall line straight across the corridor, from side wall to side wall: `wall-911` and `wall-912` (E-01). The floor is unchanged and runs up to the line from both sides.
- **Finding F001**: refused. It wanted short wall ends with an opening between them; the remark replaces that, as the bars never open.
- **Handoff**: the entry `gates` said both ways are open. It now says they are closed, and why the floor goes on.
- Nothing else in the drawing was changed.

Still true from the run before:

- The east part (large hall, chamber, round chamber) is drawn, though the game map lacks it.
- The six platforms have a ledge on three sides and are open where the steps go up. `svgq.py lint` calls these ends loose; that is meant.
- The machine has no outline; the decorator adds the landmark.

## Unsure

- That the bars never open rests on the test in the game that the remark names. The 3D view shows bars across the whole arch at both places, but cannot show whether they move.
- The frames of doors _5e6 and _5e7 are wall ends 2 px long; they hardly show at this scale, and lint calls them stubs.
''')
