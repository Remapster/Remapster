import json
h=[x for x in json.load(open('out/handoff.json')) if x['id'] not in('corner-pits','rocks-on-floor')]
ponds=[(696,1207),(584,1096),(695,1095),(711,841),(825,887),(824,968),(904,712),(1016,776),(952,1080),(1032,1032),(1336,776),(1209,888),(1464,903),(1401,1080)]
h[:0]=[
{"id":"corner-ponds","for":["decorator","reviewer"],"text":"The 14 corners of the caves are ponds, no pits (remark hollows-with-water, W-12, S-03). Each is a closed wall line without a mark, wall-1 to wall-14, with no floor inside. Decorator: fill each, right up to its line, with the pond colour rm-f-pond; no brown fill and no red arrow. Points inside them: "+", ".join("(%d, %d)"%p for p in ponds)+". This takes back the older handoffs corner-pits (cartographer) and corner-pits-no-water (surveyor), which called them dry: the floor data has deep water at the bottom of all 14, which the 3D view does not show."},
{"id":"boulders","for":["decorator","reviewer"],"text":"New in this run: 14 boulders that stand free in the caves have a closed outline with bare paper inside (W-08, the rule of 2026-12-30), wall-15 to wall-28. Each is 12 to 15 px long and about 3 to 4 yalm high, with steep sides. The game map leaves them out. They are rock, not water: leave them unfilled. The floor data runs over them, so whether a player can climb one is not tried in the game."},
{"id":"rocks-on-floor","for":["decorator","reviewer"],"text":"The other grey patches in the caves and tunnels are low mounds, or round rocks of about 5 px. They have no line; the game map draws none either."},
{"id":"tunnel-shelves","for":["reviewer"],"text":"Along both walls of the steep tunnels, as at G-7 and H-7 (948,930 and 972,927), run narrow shelves of rock, up to about 10 px wide, which the brief lists as out of reach. They have no line of their own on purpose (W-05, a steep bank at the foot of a wall); the game map draws none. svgq finish still lists their drops."}]
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Gustav Tunnel, map 212/2, round r0 (regeneration ticket)

## Remarks
- **hollows-with-water**: done. `data-pit` is off wall-1 to wall-14, so compose no longer fills them brown. Their lines have the same place and size, with no floor inside. The handoff asks the decorator for the pond colour (rm-f-pond) in each and takes back what the older handoffs said about dry pits.

There were no findings.

## Also changed
- 14 boulders that stand free in the caves now have a closed outline with bare paper inside (wall-15 to wall-28), after the rule of 2026-12-30 for free-standing rocks in caves (W-08). They are 12 to 15 px long and about 3 to 4 yalm high. The last run had left them out as low mounds.

## Left as it was, on purpose
- All other walls, the floor's outer edge and the passage to map 212/1.
- Low mounds and round rocks of about 5 px have no line.
- The narrow shelves along the walls of the steep tunnels (G-7, H-7 and others like them) have no line of their own: they are up to about 10 px wide and the game map draws none.

## Checks
CHECKS

## Unsure
- Whether a player can climb a boulder. The sides are steep in the height map, but the floor data runs over them. If an editor finds that people walk over them, wall-15 to wall-28 and their holes in the floor go.
- Some shelves stand 2 to 4 yalm over the tunnel floor, more than the 2 yalm of W-05; I took them as steep banks.
""")
