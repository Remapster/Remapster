# Decorator, map 52/1 Bhaflau Thickets, r1

## This round
- The way to the east watchtower is now open floor with plain walls (F004). Nothing of the decor lies on it, and no bush stands on it in the preview. decor.svg and labels.json are as in r0.
- compose spreads the bushes anew when the drawing changes, so some stand a little elsewhere than in r0. Every thicket still shows at least one.

## Remarks
- alzadaal-name-at-cave-mouth: done. The name stands on the sea in two lines, with a straight leader to a dot in the cave's mouth at (816,768). The arrow is gone.
- whitegate-exit: done. New exit label "Aht Urhgan / Whitegate" with a link to zone 50, with place and leader as asked, and no arrow.
- ulhaba-signal-tower: done, stencil tower-aht-urhgan, its foot at (1144,901). The leader's dot moved up 6 px, off a line of the new tower. The name stays.
- bushes-not-trees: done, all 44 thickets are filled with bushes. thicket-37 stayed empty at its old place, so it moved 34 px east and 14 px south, nearer to the clump of the game map there.
- watchtowers: done, watchtower-aht-urhgan at (782,1164) and watchtower-whitegate at (1264,1119). The name Ahmibi Watchtower stays.

## The ticket
- The banner of Aht Urhgan (N-16) stands south of Al Zahbi, in I-11 to K-13, at 80 % of its size: the free place nearest to the exits that `svgq.py banner` gives. It names no small label to take out.
- The water, the pond and the other names are unchanged. The narrower road to Al Zahbi and the new lane at the west cave touch nothing of the decor.

## Unsure
- The bush of thicket-11 stands close above the name Cape Mazklah, about 2 px clear of it.
- The leader to Aht Urhgan Whitegate crosses the room's outline, the field's wall and the coast, one line more than N-11 allows. The remark gives this course. It passes 15 px beside the name Ulhaba Signal Tower.
- The dot of Ahmibi Watchtower lies in the tower's arch and touches the arch's thin line. The tower has no larger free spot at that height, and the name was to stay.
- The dot of Alzadaal Undersea Ruins nearly fills the cave, which is only 8 px wide.
- The west leader to Aydeewa Subterrane crosses the cave's dashes, the pale beach line and the coast, one line more than N-11 allows.
- Aydeewa Subterrane, Halvung, Alzadaal Undersea Ruins, Aht Urhgan Whitegate and Ulhaba Signal Tower stand on the sea. `svgq.py labels` reports that.
- The east watchtower stands north of its true place, so that its room shows.
- Cape Mazklah is one type smaller (door) to fit on the narrow land.
- The pond is as small as the cartographer's outline of it; the game map draws it larger and further south.
