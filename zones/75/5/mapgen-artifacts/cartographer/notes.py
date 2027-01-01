import json
p='out/handoff.json'
d=json.load(open(p))
for e in d:
    if e['id']=='platform-pit':
        e['for']=['decorator','reviewer','editor']
        e['text']+=" Checked again for ticket-2026-12-31 and left as it is: the pale ring (ledge-tda9db) is the outer edge of the platform, between its top at 6 yalms and the low floor at -0.5, and nobody gets to either. The rim of the brown shaft (wall-4) and the sides of the walkway are the lines beside the walked floor, and they have full strength already. For the editor: the remark says that 73/7, 74/7 and 76/5 draw this ring in full. Those are other zones, which this session could not see. If all four are to look alike, an editor decides which way."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Bhaflau Remnants, map 75/5, round r0

Regeneration for a ticket opened by hand, with one remark to check first. The drawing is unchanged. No findings were open.

## The remark
- ticket-2026-12-31, the pale ring round the brown pit (ledge-tda9db): checked, not carried out, as its reason does not hold here.
  - The pale line is not the rim of the pit. It is the outer edge of the round platform, about 7 px further out. On one side of it is the platform's top at 6 yalms, on the other the low floor at -0.5. The data has people on neither.
  - It meets the walkway only with its two ends, at (1016,991) and (1032,991). The lines beside the walked floor are the sides of the walkway and the rim of the pit (wall-4). Both have full strength already.
  - F-03 asks for paler lines on each wall of a part nobody reaches, not only on its outer walls. F002 named this line for that reason.
  - Z-01 is about the maps of one zone. 73/7, 74/7 and 76/5 are in other zones.

## Moved or left out on purpose, as before
- Double wall faces at the doorways are one line, up to 3 px off the data.
- The platform's ring is about 1 px wider than it is.
- Left out: the rim of the shaft under the walkway, the balcony north of the arcade, the recesses with closed doors, column bases, broken columns and metal arms.
- `_23x` is a trap door or lid in the floor: plain floor.

## Unsure
- I could not see 73/7, 74/7 and 76/5, so I do not know whether the platform is out of reach there too. If the four are to look alike, an editor decides which way.
- The game map gives the curved end the same floor colour as the rest of the hall. For such a part F-03 lets an editor decide between pale and full lines. It stays pale until then.
- That nobody gets there comes from the simulated walker and the unseen walls in the data, not from a try in the game.
''')
