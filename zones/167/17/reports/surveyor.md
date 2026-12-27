# Survey of 167/17, Bostaunieux Oubliette, r0

One trim, `tunnels`: the map has one level of floor, so one version shows it all.

- One operation: `cut` everything more than 2 yalms over the floor (vaults, arches, chamber ceilings). At 3 yalms the cover failed (97.99% of the trim, 96.43% of all floor), because small ledges in the walls lift the cut and leave pieces of the vault standing.
- Cover: passes. 99.65% of the trim's target, 98.06% of all floor (the limit is 98%). No patch of 20 square map units or more is hidden.
- Wall lines: previewed with the defaults. They follow the walls but break at the pillars. No setting changed.
- The trim removes no shape the game map draws.
- Feedback and findings: none.

## What later roles must know

In `handoff.json`: `channel`, `grate-1` to `grate-8`, `niches-west`, `niches-east`, `arches`, `passage-16`.

## Unsure

- `channel`: the data calls the middle of the tunnels water, 5607 square yalms, more than the walkable floor (4053). Neither the 3D view nor the game map shows water. I read it as floor people can step down to, but the data does not confirm that they can.
- The game map has no measured shift. By eye it lies within a few map units of the data.
- `niches-west`, `niches-east`: they stay in the floor count. I did not mark them `notfloor`, since the cover passes without it.
