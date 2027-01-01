import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='boats-l6-drawn':
        e['text']="L-6, by the remark l6-north-boat: two wrecked boats are drawn, the western and the eastern one, in front of the wall that closes the way. The northern one, at about (1475, 699), lay behind that wall and is taken out. After F001 each is one plain, pointed hull, clear of the walls and of the other boat. They are simplified and not exact: in the data the wrecks and rocks reach from wall to wall, and the slivers of floor beside the hulls are no way through. The game map does not show the boats, and still shows the way going on north."
h.append({"applies_to":{"box":[808,776,1352,1172]},"for":["reviewer"],"id":"no-teleport-names","text":"After F002 the three teleport names of the original, 103/0, are taken out: Abyssea - Misareaux, Lufaise Meadows and Dynamis - Valkurm. This zone's data has none of these teleports. The brief lists a way to Valkurm Dunes (103) at (964, 936), set by hand and without an id; it has no name on the map, as F002 asks to put nothing in their place."})
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([
{"id":"F002","reply":"fixed","text":"The three labels are taken out of labels.json with their leaders and links, and nothing stands in their place. Outpost, Siren Sands, Whitebone Sands and Sea of Zafmlug are unchanged.","changed":["teleport.maw_abyssea_left:216","teleport.swirling_vortex:24","teleport.dynamis:39"]},
{"id":"F001","reply":"fixed","text":"Both boats are redrawn as one plain, pointed hull each, without the notch, at the same places in front of the closing wall. They no longer touch the walls or each other, and 2 to 3 px of paper show inside. They stay small, as the way is only about 17 px wide there.","changed":["boat-l6-west","boat-l6-east"]}],
open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Dynamis - Valkurm (39/0), decorator, round r0

## Remarks
- l6-north-boat: followed. The northern wrecked boat at L-6 was already taken out in the last run and is still gone. The western and the eastern one stay.

## Findings
- F002: fixed. The names Abyssea - Misareaux, Lufaise Meadows and Dynamis - Valkurm are taken out, with their leaders and links. They belong to teleports of the original that this zone does not have.
- F001: fixed. The two boats at L-6 are now one plain, pointed hull each, clear of the walls and of each other.

All other labels and decor are unchanged.

## Checked in the preview
- L-6 beside the texture and at zoom 2, G-6 to J-9 beside the game map, and the whole map.

## Unsure
- The brief lists a way to Valkurm Dunes at (964, 936), set by hand. It has no name on the map, as F002 asks for nothing in place of the names. An editor may want one there.
- L-6: the boats are still small, and simplified. The slivers of floor beside them are no way through; the wall behind them closes the way.
- Sea of Zafmlug: the label check reports the grid line y=1600, at the foot of "OF". The position is the original's, so I left it.
- This zone's own game map prints no place names. The four names come from the original's game map.
- The checks list two things that the original has too, left alone: the outpost's fill lies on its own wall, and the Outpost leader ends on the outpost, which is not floor.
""")
