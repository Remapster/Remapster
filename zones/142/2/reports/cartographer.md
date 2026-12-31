# Yughott Grotto, 142/2: cartographer, r0

A run for the regeneration ticket on the sides of the ways past the exits (E-02), with one remark and no open finding.

**burrows-out, done.** The five burrows are out, floor and walls: floor-2 to floor-6 and wall-1 to wall-5. The cave wall was already one line past each mouth and runs on closed there. `walkable.geojson` has no floor in any of the five, and the game map draws none of them. The remark is Bev's; no editor's remark speaks against it, and W-07 asks for the same. The group "Side tunnels" was empty after that and is gone.

**The ways past the exits (E-02).** Their sides are solid now and fade out at all three exits. compose does this by itself in a cave, so nothing had to change in the drawing. No gate, building or upper floor lies over them here, so no floor has `data-covered`.

**Changed for the style guide.** Four low rocks nobody can climb, at (1040, 744), (1129, 930), (1044, 1002) and (1239, 1043), have bare paper inside now, like the two pillars (W-08 of 2026-12-30: rocks from about 10 px across). Their lines are the same; only the floor inside is cut out.

**Left as it was.** The cave walls, the floor past the exits, and the six side tunnels people can walk into.

**Checks.** `svgq finish` is clear: no loose end, all three exits reached, no island, no drop without a line. The preview of the whole cave and of the three exits was looked at, the east exits beside the game map.

**Unsure.**
- Two pillars, (920, 871) and (1064, 921), and the hump at (1004, 816) are 8 to 10 px across, just at the limit of W-08. They have no line, as before.
- The six side tunnels people can walk into are not on the game map. The remark does not name them and people reach their floor, so they stay (F-02).
- The decorator's fill of the four rocks (F002) may no longer be needed. The handoff says so.
