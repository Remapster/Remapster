# Cirdas Caverns, 270/2, round r0 (regeneration ticket)

One name is added. `decor.svg` is unchanged and still has no shapes.

- **ticket-2026-12-31**: done. "Ra'Kaznar Inner Court" stands beside the teleport in H-6, type door, in two lines, just right of the small north chamber. It is 8 px clear of the wall, lies between two grid lines and needs no leader.
- **Findings**: none this round.
- **The rest of the map**: left as it was. The earlier session found no water, stairs or landmarks to draw.

## Unsure: please check

**Does this teleport lead to Ra'Kaznar Inner Court, or do people only arrive at it?** N-02 gives a teleport to another zone its name, and a place of arrival none. The sources here disagree:

- The brief's table of exits marks (989, 764) as "people only arrive here", and the teleport at (922, 1210) in G-9 as "people only leave here", to Yorcia Weald.
- `features.geojson` has the marker `zone_to` for Ra'Kaznar Inner Court at (989, 764), and `zone_from_2` for Yorcia Weald at (721, 1423), outside the cave.

Both were set by hand, and nothing here settles it. I followed the ticket. If the brief is right, the name in H-6 should go and "Yorcia Weald" should stand beside (922, 1210) instead. I did not add that one, as the ticket says nothing else is to change. It is in `handoff.json` as `teleport-direction`.
