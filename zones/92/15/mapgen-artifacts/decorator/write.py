import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='gate-no-symbol':
        e['text']="A gate with a keyhole stands across the whole tunnel at x 1088, and the wall closes the way there (F001, accepted). No symbol, name or arrow is added."
h.append({"id":"no-arrows-l8-m8","for":["reviewer","cartographer"],"applies_to":{"box":[1491,976,1721,1027]},
"text":"The original has two red one-way arrows here, one-way-z434 and one-way-z432, at its exits to Qulun Dome. Those exits are gone in this zone (brief, rows 6 and 7), so the arrows are left out on purpose (F002). In a later run for the original they may come over again: take them out again. mg view shows doors _2k4 and _2k6 with the same grille on both sides and level floor at them; no data here says whether they open from one side only."})
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"Both arrows are taken out and nothing stands in their place; decor.svg has no shapes again, and the preview shows plain floor in both tunnels. I checked the reason first: the exits z434 and z432 are gone here (brief, rows 6 and 7), the height map shows a ramp at one arrow and level floor at the other, and stops.geojson is empty. I also looked at doors _2k4 and _2k6 from both sides in mg view: the same grille on each side, no step, no lever in view. So I know of no sign that either opens from one side only, but the data here does not settle it; only the game can. No arrow is added at the doors.","changed":["one-way-z434","one-way-z432"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 92/15, regeneration run, round r0

Two red one-way arrows are taken out. The map again has no water, landmark, decoration or label, on purpose.

- **F002, fixed:** `one-way-z434` (L-8) and `one-way-z432` (M-8) came over from the original, where they stand at exits to Qulun Dome. Those exits are gone here, and there is no drop at either place. Nothing stands in their place.
- **Remarks:** none.
- **Why empty:** the game map shows only tunnels and prints no name on them, there is no water, and this map has no exit.
- **From the earlier run, still so:** the ways to 92/0 have no stairs; the tunnel in L-8 is a ramp. Table rows 1 to 4 are too small to draw.
- **Checks:** `decor-check`, `labels` and `leaders` are clean. `reach` names one spot, the edge of door _2k5 at (1561, 960), which the handoff says is meant. I looked at the preview of the whole drawn area.

## Unsure

- Whether doors _2k4 and _2k6 open from both sides. They look alike from each side in 3D, but no data here says how they open. If one opens from one side only, a red arrow belongs at that door.
- The brief says no path reaches the west tunnels. They stay, as the game map shows them and stairs from 92/1 join them. Whether people can come down there can only be seen in the game.
- The game map has a burnt hole over L-8 and part of M-8, so it cannot show whether a landmark was printed there. The texture shows none.
""")
