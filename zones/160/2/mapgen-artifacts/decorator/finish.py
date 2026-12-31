import json
p='out/decor.svg'; s=open(p).read()
g='<g id="northwest-chamber" data-name="Northwest chamber">\n</g>\n'
assert s.count(g)==1; open(p,'w').write(s.replace(g,''))
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('north-cut','exit-arrow-past-chamber')]
h.insert(0,{"id":"exit-arrow-at-way-end","for":["reviewer"],"applies_to":{"box":[210,480,500,580]},"text":"By remark chamber-exit-arrow the exit arrow starts at the end of the short way, at px (464, 525), and the name stands beside its head. The way's faded mouth has its middle at about y 514, so the arrow starts in its lower half: that is the spot the remark gives, and the height of the zone line. The name is in two lines because on one it runs past the frame."})
for e in h:
    if e['id']=='no-names-on-game-map': e['applies_to']['box']=[210,480,1532,1660]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Report: Den of Rancor, map 160/2, r0 (regeneration ticket)

## Remarks
- chamber-exit-arrow: done. The arrow to Sacrificial Chamber starts at px (464, 525), where the short way ends, and points west. The name stands beside its head, some 130 px further east than before. It stays in two lines, as on one it runs past the frame.

There were no findings.

## Changed besides
- The empty group of the round chamber is gone from decor.svg, as the chamber is gone from the floorplan.
- Handoff: the notes on the old arrow place and on the hard edge at y 448 are out, as both are settled.

## Kept from the last run
- Three red arrows at the ledges of the high tunnels (to 160/6, 160/4 and 160/3).
- The standing stones in the halls, the four lantern posts south of the gate and the lantern tower in the southeast chamber.
- No water, gold buildings, woods or stairs, and no place names: the game map has none.

## Unsure of
- The arrow starts in the lower half of the way's faded mouth, whose middle is at about y 514. The remark gives y 525, so it stands there.
- The standing stones are not on the game map. They can go if the editors want the halls as plain as there.
''')
