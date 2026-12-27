# Zone review r0, zone 92 (Beadeaux [S])

Looked at: 92/1 and 92/15, whole beside the game map; the four stairways between them from both sides; the open ends of 92/15 in 3D.

One finding, for the cartographer of 92/15: a wall closes the west tunnels' east end at (1088, 928), where the game map draws it open and the tunnel goes on behind a gate.

## Unsure

- **The gate at (1088, 928).** I see a barred gate with a keyhole, but not whether players can open it in this zone. It is not in `doors.md`. If it is closed for good and the map counts as an alternate, the wall is right and the finding falls.
- **The west tunnels have no walkable floor in the data.** `walkable.geojson` of 92/15 and `zone.webp` have only the east and south tunnels. `passages.json` still joins both west stairways to 92/15, the game map draws these tunnels, and I saw nothing that blocks them in the 3D views I took near the stairs. I took it for a gap in the data and raised nothing. If players really cannot get in, their lines should be paler (F-03), or the part left out on an alternate (E-11).
- **The chamber behind the gate**, at about (1181, 993), is on no map. The game map does not show it, so I asked only for the open end.
- **The two open ends at (1504, 960) and (1567, 960)** lead through doors to floor that `passages.json` calls map 0. No such map is among the finished ones, nor listed as unfinished. I took it as floor the game gives no map (F-04).
- **The green of the game map on 92/1** is brown mud in the texture, and people walk on it. It is drawn as low ground, not water. I agree with that.
