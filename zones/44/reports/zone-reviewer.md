# Zone review r0, zone 44

44/1 and 44/2 show the same island twice, at two places in the zone. The game map is the same file, and the 3D views I compared look the same. There is no passage between them in the data and none is drawn, so there was none to follow. Neither map has labels or exits.

Seven findings: three medium, four low. The main one is the coast of 44/2, which runs behind the cliffs because the trim has their tops cut away. The water follows it, so that is a second finding.

## Unsure

- **Rocks**: 44/1 cuts sixteen boulders out of the floor, 44/2 draws none. In 3D they look solid. `walkable.geojson` has no hole at the seven I checked, on either map, so I asked 44/1 to drop them. I did not test whether they stop a player in the game. If they do, 44/2 should have them instead.
- **Map #1 on both titles**: perhaps meant, as both maps have number 1 in Remapster in `frame.json`. For the editors.
- **Coast points**: the finding quotes the points of 44/1. They fit the game map by eye; I did not measure them all.
- **Trim of 44/2**: I gave the coast to the cartographer, who can see the whole land with `mg view --of zone`. If that is not enough, the surveyor has to bring the cliff tops back into the trim.
- **Not raised**: the covered ways are a little longer on 44/1 than on 44/2, and 44/2 has one small extra hill at 1084, 1134, where the 3D view has a small peak.
