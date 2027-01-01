import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='no-drop-arrow':
        e['for']=['reviewer']
        e['text']=("No arrow stands at the ledge between the hall and its lower east part, and that is meant (remark no-drop-low-hall): "
          "tried in the game, nobody can drop there or climb up. svgq reach still says that people can drop in; the remark goes before it. "
          "The ledge line stays whole and at full strength. The outer wall of the east part, wall-t36b5b, is pale on purpose: "
          "Akaden decided it on 2026-12-31 for all twelve maps of the zone (ticket-2026-12-31, F-03, Z-01).")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Decorator, map 72/8, r0 of the regeneration run for the pale terrace

Nothing in `decor.svg` or `labels.json` changed. The ticket concerns the outer wall of the low terrace in I-8, which is the cartographer's and is pale in the drawing now. In the preview it shows pale; the ledge, the walls of the hall and the two pillars keep full strength. No decor of mine lies on the terrace.

Remarks:
- no-drop-low-hall: still followed. No arrow at the ledge, and the ledge line has no gap.
- platform-stencil: still followed. Both platforms are the stencil `teleporter-aht-urhgan`, upright, 20 px square, middles at 1066,982 and 1093,1024.

No open findings. The checks of labels, leaders and decor are clean.

Changed: the handoff entry no-drop-arrow. It left the paler lines open; Akaden has decided them, so it now says that they are meant.

Unsure of:
- Whether the terrace looks the same as on the other eleven maps of the zone: this folder has only this map.
''')
