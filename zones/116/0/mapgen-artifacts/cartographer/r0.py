import json
p='out/drawing.svg'; s=open(p).read()
a='d="M100,1816 L102,1818 '
assert s.count(a)==1
open(p,'w').write(s.replace(a,'d="M64,1841 L71,1838 L80,1836 L86,1833 L91,1829 L94,1822 L100,1816 L102,1818 '))
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='coast-game-map':
        e['applies_to']['box']=[64,1300,1600,1984]
        e['text']=("The data has no coast west of x 815 and east of x 1120. Those shore lines (wall-52, wall-53, wall-54) are traced from the game map, moved to fit the data, and join the data's shore: lay the sea's edge on them. The sea lies south of them and goes on to the west and south edge of the map (x 64, y 1984), under its name too. wall-52 now runs on to the west edge at (64,1841); before, it stopped at (100,1816). The shore is open at the Windurst crest, near (390,1304) and (547,1315), and at (1596,1852) in the east. There the game map ends the shore line, and its sea fades out by about x 1610, beside the compass. No line is drawn further east, as neither the data nor the game map shows one: the sea needs a soft end there, not a straight cut.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; r=open(p).read()
i=r.index('## Round r1')
r='''# East Sarutabaruta, 116/0, run of 2026-12-27, round r0

## This round
- There were no remarks and no findings. The regeneration ticket asks that the sea goes on to the edge of the map.
- wall-52, the west coast, stopped at (100,1816), 36 px before the west edge. It now follows the game map's faint line to about (80,1836) and goes on to the edge at (64,1841). The last 16 px are my own.
- Nothing else in the drawing changed. The names and the sea's fill are other roles' work; the handoff says how far the sea goes.

## Unsure in this round
- In the east the shore still ends at (1596,1852). The game map stops there and lets the sea fade out beside the compass. If the editors want the sea to reach the east edge too, they must say where the shore runs.
- `water-names.json` is not in my folder, so I did not check the names' places against the coast.

# From the run of 2026-12-23

'''+r[i:]
open(p,'w').write(r)
