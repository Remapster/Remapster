# Marjami Ravine 266/0, decorator, r0

There were no remarks and no findings. The ticket (#84) is about hills nobody can walk onto; the cartographer has taken the floor out of five of them.

## Checked for the ticket
- No water, tent, landmark or label stands in one of the five hills (J-9, D-10, K-11 to K-12, L-11 to L-12, L-9 to M-9). I left them empty, as the game map does.
- The ways between the hills, dead ends too, have no decor that blocks them.
- I traced the river from the new floorplan again: its shape is the same as before, so it still ends on the drawn banks.
- `decor-check` and `labels --full` report nothing wrong.

## Changed
- `decor.svg` and `labels.json`: nothing.
- `handoff.json`: new entry `hills-empty`; the four older ones still hold.

## On the map, from the last run
- **Water**: the river with both branches and seven islets. The game map shows only the southernmost islet.
- **Waterfalls**: two on the main river, in H-9 and H-10.
- **Mountain**: one stencil on the north plateau.
- **Camps**: eleven tents, and the throne on its dais in I-10. Neither is on the game map.
- **Labels**: the two exits, Woh Gates and Dho Gates. The game map prints no other name.
- **Left out**: trees, stairs, one-way arrows, and falls on the two narrow branches.

## Unsure
- Whether the tents and the throne help, or are more than the map needs.
- Whether a third fall belongs near (992, 1290), where the game map has a darker band.
- The mountain is smaller than on the game map, because stencils may grow by 10 % at most.
- The strip in J-13 is not on the game map (handoff `strip-south`).
- The dark wedge of tone south of the mountain still shows in my preview. It is F003, for compose; I did not draw over it.
- An earlier session of mine took the oval in H-6 to H-7 for a pit. The cartographer now shows that it holds the home point, so it is floor. I had drawn nothing there.
