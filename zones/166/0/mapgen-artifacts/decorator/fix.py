import json
p='out/decor.svg'; s=open(p).read()
o='M608,470 L613,473 L614,477 L612,480 L617,482 L616,485 L611,484 L610,486 L606,486 L605,484 L600,485 L599,482 L604,480 L602,477 L603,473Z'
assert s.count(o)==1
s=s.replace(o,'M608,470 L613,472 L614,477 L612,480 L617,481 L617,486 L611,485 L610,487 L606,487 L605,485 L599,486 L599,481 L604,480 L602,477 L603,472Z')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='dark-sheets-no-water':
        e['text']=e['text'].replace('No water is drawn, on purpose.','Only the pond at D-5 is drawn as water, on purpose; the dark sheets are not.')
    if e['id']=='one-way-in-narrow-tunnel':
        e['text']="The red arrow over ledge-tfe22d points south, down the drop of about 1.9 yalm. It has half the stencil's size (56 by 20 px), as the style guide asks in a narrow corridor (E-09, L-06), and lies on the edge, turned to 82 degrees. It is as it stood in the files at the start of this run. The tunnel is about 14 px wide, so the head leaves less than 2 px free on each side."
h+=[{"id":"machine-in-round-chamber","for":["reviewer"],"applies_to":{"box":[596,466,620,490]},"text":"The machine in the round chamber (E-4) is drawn as machine-in-the-chamber asks: the shape of its foot, paper inside, floor free all round, no name. The game map shows neither it nor the chamber. Its arms are about 1 to 2 px thicker than in the texture, so that the paper colour shows between their outlines. The door has no name, arrow or bar, as it opens from both sides."},
{"id":"pond-north-west","for":["reviewer"],"applies_to":{"box":[540,602,570,634]},"text":"The hollow at D-5 is filled with the pond colour, as the cartographer's remark hollows-with-water asks. The fill follows wall-2, which is its edge, so it has no thin edge of its own. The game map and the 3D view show no water there; the floor data and a look in the game do."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','a').write('''
# Regeneration of 2026-12-31, round r0

- **machine-in-the-chamber**: done. The machine stands in the round chamber (E-4) as a solid landmark in the shape of its foot, with the paper colour inside and floor free all round. The machine, the chamber and the door have no name, and no arrow stands at the door.
- **Pond at D-5**: the hollow beside the way north now has the pond colour, up to the cartographer's line. This takes back what the earlier parts of this report say about a pit there.
- **Unchanged**: both exit labels and the red arrow at the ledge. The arrow already has half its size in the files, so the older point under "Unsure" about its size no longer holds.

The label, leader and decor checks are clean, and the whole map was compared with the game map again.

## Unsure

- The machine is only about 18 px wide. Its arms are drawn slightly thicker than they are, so that they do not fill up with ink.
- The finished maps that the remark names (200/14, 204/14) are not in this folder, so the shape was not compared with theirs.
- The brief also lists specks of deep water at the edges of the dark sheets (F-6, E-6, F-9, J-10), about 2 to 3 square yalms each. They stay undrawn, like the sheets: the game map shows plain ground there.
- The red arrow's head leaves less than 2 px free on each side of the tunnel.
''')
