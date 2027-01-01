# Review r0 of map 206/0, Qu'Bia Arena (regeneration ticket)

The ticket is carried out: corridor and chamber have built walls and laid floor, no longer natural ones. Nothing new was raised. F004, the reach data, stays open for the editors.

## The ticket

The texture shows mottled stone without joints or tiles, so it does not settle the question alone. The shapes do: in the 3D view the corridor has a flat floor, a straight moulding along its walls and even ribs, and the chamber has a many-sided platform with two edged steps. That is cut stone, so built is right (W-01, F-01). The three pillars are rounded in the data and keep their rounded outline.

## Routes

- From the arrival at (890, 1028) east to the round chamber, G-8 to L-8: open all the way, no line across. The two low steps and the platform read as floor to walk on.
- Round the platform inside the chamber, J-7 to M-9: the three pillars read as solid. Beside their tips the way goes over the platform's low edge, about 0.4 yalm.
- From the chamber west to Fei'Yin, J-8 to F-8: the way fades out, and arrow and name follow it.

## Checks

`svgq.py finish` lists 13 drops. All lie in the hall or at the gate, which are not drawn on purpose; they come from F004. Lint, reach, doors, labels, leaders and decor-check are clear. `reach` judges by the wrong floor (F004), so corridor and chamber were checked by eye against the texture, the heights and the 3D view.

## Unsure

- Built or natural is a judgement: the stone's surface looks rough, and only its shapes are cut.
- The ticket compares the chamber with the one on 206/101. That map is not in this folder, so whether the two are drawn alike (T-07) was not checked.
- There is no game map, and nobody tried this in the game. That the east side is the walked one rests on the arrival box, the direction of the zone line and the shut gate.
- The floor data has nothing for corridor and chamber, so unseen walls there cannot be ruled out until F004 is fixed.
- The ring and hexagons on the platform are the pattern of its floor. An editor may find them too much.
