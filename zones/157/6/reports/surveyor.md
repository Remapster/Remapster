# Surveyor report, 157/6 (Middle Delkfutt's Tower, sixth floor), r0

One trim, `sixth-floor`, shows the whole map. No walkable storeys lie over each other here.

## Operations
- `cut` 2 yalms over the floor: ceilings, arches and upper walls. The default-like 3 also passes (98.2%), but leaves wall bulges over the corridor edges; 2 gives 99.4% and clean edges.
- `keep` the three warp platforms: people climb them and the game map draws them. The cut would slice them.
- `notfloor` above 82.6 yalms: ledges on walls, tops of door arches, crystal tips. The highest floor people reach is 81.96.

## Cover
Passes: 99.4% of the target and of the whole floor. No patch of 20 square map units or more is missing. Most of what stays hidden is the floor under the warp platforms.

## Wall lines
Default settings. All rooms, corridors, the hall and its core have lines. The sides of the south passage are incomplete and the warp platforms have only pieces of a rim; both are in the handoff.

## Remarks and findings
None in this round.

## Unsure
- That the northeast room is reached by warp follows from its platform and the missing corridor; the data does not say so.
- The three thin pipes in the hall are cut, since the game map leaves them out. A `keep` would bring them back.
