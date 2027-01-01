import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='auction-house-name-kept':
        e['text']=e['text'].replace("It is now the only name on the map.","Beside it the map has only the exit name Windurst Walls.")
d.append({"id":"exit-name-windurst-walls","for":["reviewer"],"applies_to":{"box":[109,1652,300,1680]},"text":"The exit name Windurst Walls (F001) stands west of the closed wall wall-tbc5ee, between the two mounds, 26 px from the exit's point (300, 1680), so it has no leader. It names the way out of the event at that point, not the stairway behind the wall, which stays left out (E-11). It has no exit arrow. The point is set by hand and not exact."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
r=[{"id":"F001","reply":"fixed","text":"The label dynamis-windurst is out. The exit is named Windurst Walls, type door, with the brief as source in its note. It stands on empty paper west of the closed wall, between the two mounds, 26 px from (300, 1680), so it has no leader. No exit arrow; the wall wall-tbc5ee is untouched.","changed":["dynamis-windurst","windurst-walls"]},
{"id":"F002","reply":"fixed","text":"The label dynamis-windurst-d is out, and nothing takes its place. The label check now passes for every label.","changed":["dynamis-windurst-d"]}]
json.dump(r,open('out/replies.json','w'),indent=2); open('out/replies.json','a').write('\n')
open('out/report.md','w').write('''# Decorator, map 187/0 (Dynamis - Windurst), round r0

Two findings were open, both about names that came over from the original. Only `labels.json` changed; water, landmarks and decorations are as the last run left them.

## Findings

- **F001:** fixed. "Dynamis - Windurst" at C-12 is gone. The exit at B-13 is now named "Windurst Walls", small and pale, just west of the closed wall and between the two mounds. It is 26 px from the exit's point, so it has no leader. It has no exit arrow, and the wall stays closed.
- **F002:** fixed. "Dynamis - Windurst [D]" beside the tower is gone, and nothing takes its place.

## Remarks

- **heavens-tower-no-name:** still followed. The tower has no name and keeps its shape, gold and outline. "North Auction House" stays.

## Checks

I looked at the whole preview and the whole game map. The checks of labels and decor pass. The leader of North Auction House crosses two lines, as in the approved original.

## Unsure

- The exit's point is set by hand and not exact. If it moves, the name moves with it.
- The name stands on the far side of the closed wall, where the original has its stairway. It could be read as a way through the wall. The place on the near side is too narrow for it without crossing a wall.
- The game map of this event prints no names. "North Auction House" comes from the original, and I could not check it here.
''')
