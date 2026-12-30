# Report: Western Altepa Desert (125/0), surveyor, r0 of the regeneration

## What changed

The walkable data now holds the open desert as reached floor, on level 0, together with the ruin ways and the exit caves. The old trims chose their floor by level, so they no longer fitted and the cover failed.

- `desert`: still removes nothing. Its target is now all floor of the map.
- `tunnels`: its target is now the floor the desert trim hides, box by box: the covered ruin ways and the caves to the exits.
  - The land is still dropped by mesh name, but `de_mob_coo2b_m` stays: it is the sloping entrance of the exit caves.
  - One cut over the whole map replaces two boxed ones, and opens the exit caves too. The cut over the southern ruin stays.
  - Two new cuts at a fixed height take the sand slabs off the ruins at G-9 to H-9 and west of Scorchvale.

## Cover

Passes: desert 99.31%, tunnels 98.31%, all reached floor 99.99%. Of the unreached floor, 96.23% shows in a trim.

"Floor no picture shows" lists seven patches, all unreached: five roofed ways past the zone lines, and two bits of low ground under the land.

## Wall lines

The desert's cliffs are traced now: 475 lines, 18763 px. No tracing setting was changed. Straight lines at the ends of the terrain are tile edges.

## The ticket

- #283, the whole desert: done in the trims, and the old handoffs that called the desert out of reach are replaced.
- #92, the exits' second line: labels only, nothing for the surveyor.

## Unsure

- The brief still lists 861,045 square yalm of desert from D-7 as out of reach, while the cover counts nearly all of the desert as reached. I did not find out why.
- The trenches of the ruin west of Scorchvale: the data calls them out of reach and lists no drop into them, though two exits lead there.
- The tunnels trim is close to the 98% limit. What is missing is mostly desert land inside the target boxes, which the desert trim shows.
- px (1003, 1334) and (582, 978): taken as ground under the land. The 3D views there show only the surface above.

## Remarks and findings

None this round.
