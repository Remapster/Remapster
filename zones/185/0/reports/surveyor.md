# Surveyor's report, 185/0 (Dynamis - San d'Oria), r0

**`trim.json` is unchanged.** The ticket (#350) is about what is drawn behind closings. That is floor and walls in the drawing, not something that hides floor, so no trim operation belongs to it. Marking real floor as `notfloor` to make it vanish would go against the rules for that operation.

## The trims
- `street`: streets, squares and ground floors. Everything more than 2 yalms over them is cut away.
- `walkways`: the raised walkways and the tavern's balcony, with the same cut. The porch roofs over the walkways are marked as no floor.

The cover passes: street 99.9 %, walkways 99.4 %. I looked at both trims and at the preview of their wall lines, which reported no crossings or loose ends.

"Floor no picture shows" lists two places, both on the upper ledge along the street to the Residential Area (M-4). They lie behind a closing, so they need no trim.

## The ticket
I measured where walkable floor ends at the four closed ways: Westgate, Eastgate, the way north and the Residential Area. The positions are in `handoff.json`. The three older notes that kept pale ways behind the gates are replaced there.

There were no open findings for me and no feedback, so there is no `replies.json`. F001 (cartographer) and F002 (compose) are not mine.

## Unsure
- Four raised walkways (E-8 south, D-7, K-7 west, K-7 east) show no stair, and the houses they belong to are shut. mapgen counts three of them as reached. I judged this from pictures and did not trace a path. A fine grid of height probes meant to settle part of it, at E-8 and E-7, ran out of time and gave no result. Whether E-11 covers such a walkway is for the reviewer or the editors; I left them in.
- The pictures and traced wall lines still show the ways behind the closings. The cartographer must leave them out by hand.
