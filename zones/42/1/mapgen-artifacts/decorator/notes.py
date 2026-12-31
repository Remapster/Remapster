import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='no-labels':
        e['text']="labels.json is empty on purpose: the game map prints no name but the title, the original has no label in the files handed on, and the map has no exit to another zone. The west way ends at its shut gate, wall-22 (F002), and gets no label, arrow or decor."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Decorator, map 42/1, round r0 (regeneration ticket)

No feedback and no findings were open for me. decor.svg and labels.json stay as they came, with the changes from master in them.

- **West way, G-9**: the floorplan now ends at the shut gate, wall-22 (F002, the cartographer's). No decor, label or arrow lies behind it (E-11). Only the note on it in the handoff is new.
- **The missing shops, K-7 and K-10**: the decor has nothing of them. The stubs behind their doors stay empty.
- **Ground at H-9**: a loose piece of floor about 4 yalms under the ring. The game map does not show it. Not drawn.
- **Decor**: the two flights of shaft stairs, and the paved wash floor with its pump in the south hall, lie where this zone's texture has them.
- **Labels**: none. The game map prints only the title, and there are no exits to other zones.
- **Checks**: decor-check, labels and leaders are clean. reach lists four places, all marked as meant in the handoff. I looked at the preview of the whole map beside the game map.

## Unsure

- Whether the west gate ever opens in the game. The data has no door there. If it opens, the way behind it has to come back.
- The patch from master (alternate.patch) and the original's finished map are not in this folder, so I could not check line by line that every change came over.
''')
