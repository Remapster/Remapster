# Survey of 116/0, East Sarutabaruta, round r0

The cover passes: field 100%, stairs 98.9%, all floor 100%. No patch of floor is left unseen.

## Trims

- **field**: the whole open land. Trees, palms and grass are dropped (they hid about 5% of the floor). The three towers are cut 1.25 yalm above the ground, so that the round room in each, its doorway and the top of its stairs show. The vault of the gate tunnel to Windurst Woods is cut. Rivers, lake, the three wooden bridges and the rocks are untouched.
- **stairs**: the three stairways from the tower rooms down to the Horutoto Ruins. They run under ground people walk on, so they need a trim of their own. Its wall lines are weak: the side walls of the stairs are only partly traced, and there are about 1,000 stray lines elsewhere. I tried `city_shortest_line_yalm` 6 and 8, which lost real stair walls, and `city_deepest_line_yalm` 5, 14 and 20, which did not help, so the defaults stay. The handoff tells the cartographer.

## Taken out of the count

About 25 square map units: the buttresses of the towers and the housing over the stairs in each room. The data calls them walkable. They are sloping stone against or inside the tower.

## Remarks and findings

No remarks and no open findings this round.

## This run

The regeneration ticket is about the names of waters and the reach of the drawn sea. Neither depends on the trims, so `trim.json` is unchanged. I ran the cover again, looked at both trims, the three towers and the gate close up, and previewed the wall lines. I found nothing to correct.

One entry is new in the handoff, `sea-data-edge`: the data holds only a strip of the sea, and its stepped south side is the end of the data, not a shore.

## Unsure

- Whether nobody can step on the foot of a tower buttress. I judged by shape, not in the game.
- Whether the maps should show the tower rooms open or as closed landmarks. The rule that all walkable floor shows decided for open.
- The two pieces of ground behind the ponds near (208,312) and (216,328) stay in view, though nobody reaches them.
- `water-names.json`, which the ticket names, is not in this folder, so I did not check the places of the names.
