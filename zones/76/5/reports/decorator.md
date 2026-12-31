# Decorator, map 76/5, round r1

- **F002, fixed:** my two names `teleport.west` and `teleport.east` are out. compose places "Alzadaal Undersea Ruins" itself from `exits.json`, once for each of the two teleporters; in the new preview each side has it once. `labels.json` is empty again.
- **platform-stencil, done in r0:** the five teleporter platforms are the stencil `teleporter-aht-urhgan`, upright, 20 by 20 px, their middles at the five points the remark gives. The ten old shapes are out.
- **Unchanged:** the five tread lines of the stairs in the middle corridor. No water.
- **Left out on purpose:** the debris on the south floor.
- **No one-way arrow on the ledge at y 1180:** `stops.geojson` has an unseen wall along it that stops people both ways, so it is no drop.

## Unsure

- compose's two names stand at y 1112, below the side halls and level with the top of the arena, without a leader. A reader could take them for the arena's two platforms. They lie on nothing, so I left them there.
- The unseen wall at the ledge comes from a simulated walker; nobody confirmed it in the game.
