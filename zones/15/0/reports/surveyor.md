# Surveyor report, 15/0 (Abyssea - Konschtat), rounds r0 to r4

**The cover passes: 98.1% of the trim's target and of all floor (goal 98%).** Read it with care. It passes because the walk data now treats every surface as reached (`reach` went from on to off in `frame.json`). So it says that the pictures hide little, not that the floor in the data is where players can go.

## The trim

One trim, `highlands`: open ground without roofs, bridges or rooms.

- Dropped: 20 trees over the narrow ways of the pass and at its west mouth. The game map draws none there.
- Tried and taken back in r4: marking the tops of four free-standing hills as not floor. The cover passed with it too, but the wall lines around those hills got gaps. The trim is the same as in r3.
- Eight hidden places are left. All lie under rock where terrain tiles or a rock cap overlap, and the game map draws no way there.

## The wall lines

The natural lines are traced now and follow the cliffs. Two faults remain, both in `handoff.json`: most cliffs have a second line at the top, and the pass has straight lines along tile seams. I did not trim for them.

## Unsure

- The tops of all hills and of the rim count as floor in the data. In the pass, valley and hilltop heights overlap, so marking them by box would take many boxes and could take real ways.
- Walk data with `reach` on and starting points at the markers might leave these tops out by itself. I could not try that from here.
- Whether the valley and the pass join up on foot is judged by eye.
- The game map seems to fit without a shift, by eye only.

There was no feedback and there were no findings, so there is no `replies.json`.
