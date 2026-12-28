# Review r1, map 190/2

The 7 cells of this review looked at. F001 is fixed, F002 (low, compose) stays open, nothing new.

## What I am unsure of

- **The courtyard's south wall.** It is drawn closed now, as the game's 3D data has it. Neither the cartographer nor I know of anything that opens it, but the data cannot rule out a script.
- **The passage to 190/14** (608, 960). The same kind of rock lies across it as at the two short cave ends that were left out. It is drawn open, because the brief lists it. Somebody who knows the game should say whether people get through.
- **F002.** compose may take the gap between these wall ends and the north wall for an opening, where ends keep their width. I read them as ends in the open.

## Checks

- reach: two islands, both explained by handoffs. The courtyard is reached by the stairs under its north wall; the way south cannot be reached.
- lint: the same four loose ends as before; two are F002, two are the sides of an opening.
- drops: 99 with no line, 91 in r0. Those by the courtyard's south wall lie right on wall-tcdd6d, which the map shows. That wall is now a closed polygon, and so is wall-t73383, whose drops were listed in r0 too: measure.py seems not to count polygons as drawn lines. I did not look into its code.
