# Rala Waterways (258/0), surveyor, r0

**The cover does not pass: 97.83%, and 98% is needed.** No trim can pass it with this frame. 2.09% of the reached floor lies past the east edge of the map (x 512; the floor runs on to about 533), so 97.91% is the most any trim can reach. Of the floor inside the frame, about 99.9% shows. I did not mark the floor outside as "not floor", since it is real floor.

## The trim

One trim, `waterways`. The zone is one storey of tunnels and halls with closed ceilings.

- Everything more than 3 yalm over the floor is cut, in two boxes that together leave out only the east side of the round arena.
- On the arena's east side the cut is at a fixed height of 23 yalm, so that its upper gallery (19 to 21 yalm) stays. Nobody reaches it, but it is part of the hall. With one plain cut it was missing.

"Floor no picture shows" is empty. What is still hidden inside the frame is the lower walkway at two crossings (446,155 and 446,251), where the upper one is a real bridge and stays, and thin slivers under the gates.

The wall lines were previewed with the default settings: no roof left standing. They need no special settings.

## Remarks and findings

None on this map.

## Unsure

- **The frame.** Should it be widened or moved to take in the floor to the east? The game map ends well before it, at about x 463. An editor or the coordinator has to decide; it is not in my files.
- **How much of the zone to draw.** The game map draws only some of the floor in the data. I show all of it.
- **The lone hall** (262,356) and **the arena** (454,371) have no way to them on this map. I left both in the picture.

## r1

The cover failed again, for the same reason, and `trim.json` is unchanged.

- Hidden floor inside the frame is 0.08 to 0.09%. Removing all of it would give 97.91%, and would take away two real bridges.
- Tested, not saved: with the floor past x 512 put in `exclude`, the trim shows 99.91% of its target, but the share of all floor stays at 97.83%, so the gate still fails.
- Only `notfloor` or `scenery` on the floor past x 512 would take it out of that count. The role guide forbids this for real floor, so I did not do it.

What would settle it, for the coordinator or an editor: a frame that takes in the floor to about x 533, or a decision that the map ends at x 512, with the cover then not counting floor outside the frame. The style guide says the map ends where floor begins that the game gives no map; whether that holds here is for an editor to say.

## r2

No input changed, and the cover gives the same 97.83%. `trim.json` is unchanged. The decision on the frame, described under r1, is still open; another round of the surveyor cannot replace it.

## r3

As r2: same inputs, same 97.83%, `trim.json` unchanged. Still waiting for the decision on the frame.
