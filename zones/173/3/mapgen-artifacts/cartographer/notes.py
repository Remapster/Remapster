import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='pits':
        e['applies_to']={'box':[1252,853,1308,1066]}
        e['text']=("Four deep pits, about 6 yalm below the floor, pinch both tunnels near x 1280; the way runs between each pair. "
          "Each is one closed line, ledge-1 to ledge-4, with data-pit=\"1\"; its outer side is the cave wall there, and the tunnel walls end on it. "
          "compose lays on the fill (W-12). Decorator: take out your own fills, edges and red arrows there. "
          "Ticket #350 asks for data-hole=\"1\"; data-pit is on purpose: mg view --of zone shows no floor people walk under them on any map of the zone, only short dead ends under the rock, "
          "and W-12 names the pits of the main hall, which look the same from above. The brief lists their bottoms as water at -0.7; the texture shows dark rock, and the game's map shows no water.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','a').write('''
## Run of 2026-12-27, round r0 (ticket #350)

- The four pits near x 1280 are each one closed line now (`ledge-1` to `ledge-4`), also along the cave wall. The tunnel walls are cut there and end on the pits' corners, so no second line runs along them: `wall-t67aab` is three pieces now, `wall-t576cc` and `wall-t3ccc3` two each.
- They have `data-pit="1"`, not the ticket's `data-hole="1"`. The style guide goes before the ticket: a hole has floor people walk below it (W-11), a pit has none (W-12). The 3D view of the whole zone shows only short dead ends under the rock, and W-12 names the like pits of the main hall as its example.
- The wall side of the north pit of the upper tunnel has one new point, (1291,857), to follow the opening in the texture.
- The rest of the drawing is as it was. No findings and no feedback to answer.

Unsure:
- Pit or hole: the data cannot show whether the game moves a player who falls in to another place. If it does, change `data-pit` to `data-hole` on the four lines; nothing else changes.
''')
