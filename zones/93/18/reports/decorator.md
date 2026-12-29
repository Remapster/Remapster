# Decorator, map 93/18, round r1

## Findings

- **F002, the lift is not drawn: fixed.** The platform in the north of the hall carries a roofed lift tower. In r0 I took it for a winch and left it out. It is now a plain platform with the label "Elevator". The open crane in the south-east of the hall stays out.

## The rest, as in r0

- **Water, exits:** none.
- **Other objects in the hall:** the crane, spoil heap, shed and lean-to are not on the game map and are left out (T-06).
- **Stairs:** none. The south-east tunnel climbs about 24 yalms as a ramp.
- **One-way arrows:** none. By the height map nobody gets onto the four rock shelves.

## Unsure

- Whether the lift looks the same as on 93/1 and 93/2, which I cannot see. I left out its low end ramps and used the smallest label type, the only one that fits in the hall.
- `svgq.py labels` reports the label as too close to two pillars. That is the empty lower part of its text box; the letters keep about 5 px.
- Whether the shelves are truly out of reach. The slopes I sampled are 53 to 73 degrees, over the 50 degree limit, yet `walkable.geojson` joins the shelves to the hall.
