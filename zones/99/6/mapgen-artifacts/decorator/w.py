import json
json.dump([{"id":"F006","reply":"fixed","text":"drop.island is out. stops.geojson has only three drops on this map, one at the end of each spur, and none at (1033, 990). drop.spur-west, drop.spur-north and drop.spur-south are unchanged. In the preview the west spur has one arrow, and its north wall is no longer faded.","changed":["drop.island"]}],open('out/replies.json','w'),indent=2)
h=json.load(open('out/handoff.json'))
h.append({"id":"island-arrow-gone","for":["reviewer"],"applies_to":{"box":[1020,983,1040,995]},"text":"F006, table row 3: the original's arrow drop.island is left out here on purpose. The round deck of this zone lies over the island and runs on level into its west spur, so nothing drops there. The drop is at the end of the spur, shown by drop.spur-west. If a later regeneration brings drop.island in again from 151/6, it has to go again."})
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Castle Oztroja [S], map 99/6, round r0 (regeneration ticket)

## Remark

- no-gallery-arrow: done. The red one-way arrow drop.gallery at (1068, 1073) was already gone from decor.svg when this round began. Nothing takes its place, and the ledge stays.

## Finding

- F006: fixed. The arrow drop.island at (1033, 990), which came from the original 151/6, is out. Here the round deck lies over the island, and the data has no drop at that place. The west spur now has one arrow, drop.spur-west, at its end.

Nothing else in decor.svg changed, and labels.json is as it was.

## Checked and kept

- The three arrows at the ends of the deck's spurs (F005) are unchanged.
- Pond, shore, tower and palms fit the drawing in the preview.
- No labels: the game map prints no names here, and no exit has a label.

decor-check reports nothing.

## Unsure

- The three spur arrows rest on the data alone: a drop of about 21 yalm at the end of each spur, with no unseen wall across it. Nobody has tried them in the game. If a try shows that people are stopped there, the arrows go.
- The next regeneration from 151/6 may bring drop.island in again. The handoff says so.
- The low dais in the west chamber is left out as too small. If its twin on 99/5 has one, it should be here too.
- The game map shows a small round island with a faint way east, not the deck, its spurs and the tower. The drawing follows the game's data.
""")
