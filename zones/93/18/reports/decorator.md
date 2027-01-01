# Decorator, map 93/18, regeneration run, round r0

## Remarks

- **ticket-2026-12-31, the lift (Z-01): done.** The fill of the paper colour is gone, so the floor shows through the platform. It has a ramp at each end now, at the place the texture and height maps show, in a thinner brown line. The label "Elevator" stays where it was.
- **ticket-2026-12-31, the terrace noses (W-05, F001): not mine, nothing changed.** The cartographer's drawing has these lines already, ledge-5 to ledge-8. They show in the preview, clear of the lift and the label. They get no red arrow: by the cartographer's handoff a slope in the same hall leads back up (E-09).

There are no open findings for me, so there is no `replies.json`.

## As before

- **Water, exits, stairs:** none. The south-east tunnel climbs about 24 yalms as a ramp.
- **Other objects in the hall:** the crane, spoil heap, shed and lean-to are not on the game map and are left out (T-06).

## Unsure

- Whether the ramps look the same as on 93/2 and 93/10. This sandbox does not show those maps.
- I drew the ramps up to 1 px longer than they are. At true size hardly any floor shows inside their lines.
- `svgq.py labels` still reports the label as too close to two pillars (0.4 and 1.4 px). That is the empty lower part of its text box; in the preview the letters keep about 5 px.
- Whether the four shelves are truly out of reach. The slopes sampled in an earlier run are too steep, yet `walkable.geojson` joins the shelves to the hall.
