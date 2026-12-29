# Yorcia Weald, map 263/0: surveyor, r0

## The trim

One trim, `forest`. The map is one storey: a maze of sunken paths between grass banks 6 to 9 yalms high, a round arena in the west and three tunnels.

- `cut` 3 yalms over the floor: crowns, branches and tunnel roofs.
- `keep` on the ground meshes: without it the cut opened white slits along the banks.
- `drop` of 16 stilted roots people walk under.
- `notfloor` on the tops of roots, trunks and logs.
- `notfloor` on the grass on the banks, everything over 3 yalms.

Cover: passed, 99.8% of the target and of all floor that counts. **Before the grass was marked as not floor, the same trim passed too, with 99.3% and 99.1%**, so the mark is not there to pass the cover.

Wall lines: with the grass as floor they came in about 710 short pieces; with the mark in 401 longer ones that follow the paths. Tracing settings stay at the defaults: `waist_yalm` 0.5, 2 and 3 gained nothing, `shortest_line_yalm` 14 lost lines. They were tried before the mark, not after it.

## Remarks and findings

None in this round.

## Unsure

1. **The grass on the banks.** The data says players reach it; I judged that they do not, from the steep banks and because all doors stand on the paths. Nobody checked it in the game. If people can walk there, remove the last operation of the trim. The cover lists the grass under "Floor no picture shows" because of the mark; the pictures do show it.
2. A few markers lie on or at the edge of the banks: one harvesting point (986, 775 px), waypoint_fs (1330, 977 px) and homepoint_1 (652, 1168 px). Points beside them are on the path, so I took them as rough positions.
3. The western arena counts as not reached in the data. I take it as normal floor, since a path runs into it.
4. White slits stay at the tunnel mouths, in the three rock hollows and by the spring at 219, 199. A `keep` for their lower walls did not close them.
