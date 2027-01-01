# Decorator, map 42/3 (Dynamis - Tavnazia), r0

This run is for a regeneration ticket. There was one finding for me and no remarks.

- **F004, fixed:** I took the label "Dynamis - Tavnazia" (`door.dynamis`) out of `labels.json`. It came over from the original, 26/3, where it names the way into Dynamis. Here it named the zone the player is already in, beside a closed tunnel. Nothing stands in its place, so the map has no labels now. The game map prints no place names here either.

`decor.svg` is unchanged: its three rocks match the game map. Nothing of mine lies behind the two closed tunnels, the brief's rows 1 (H-9) and 2 (I-7).

I made the preview again without the label and looked at all the drawn floor beside the game map. `decor-check` and `labels` report nothing. `reach` lists only four passages that the approved original has too.

Unsure of:

- The label may come back the next time the original's names are copied to this map. The handoff `threshold-exit-no-label` says that it is left out on purpose.
- The marker `dynamis_threshold` still stands at (1035, 1113), south of the closing wall. What becomes of it is a question for an editor (F003).
