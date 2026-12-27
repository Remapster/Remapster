# Pso'Xja, map 9/15: decor

This run brings the decor and labels to the style guide of today. There were no remarks and no findings for the decorator.

- Lifts: the ring with a star is gone from both, so they are plain platforms. The label is now "Elevator" in place of "Lift" (E-10), and each leader starts in the middle of its platform (N-11).
- Stairs (F-08), new: the west and east corridors (four flights each), the stair corridor down to -64, both sides of the hall's middle platform, the two side stairs, and the walk along the south wall. Their ends are measured in the height maps, those of the walk in the whole-zone view.
- The outline of the dark tiles on the middle platform is taken out. The floor is level there, the game map does not draw it, and it read as a ledge.
- The style classes in decor.svg are those of today.
- Pits have no fill, edge or arrow from the decorator (W-12).
- The game map shows no landmarks, names or water here, and the brief lists no exits.

Unsure of:
- The west "Elevator" is turned on its side, the east one is level. A level label does not fit between the corridor and the hall.
- The west leader is drawn in decor.svg, because compose places the leader of a turned label wrongly. That is worth a fix in compose; the leader can then go back to labels.json.
- The flights on the south walk are placed by eye from the 3D view, to a few px.
- Taking out the outline of the tiles was a choice of mine; no rule asks for it.
