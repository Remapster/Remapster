# Review r0 for regeneration ticket #208, Lufaise Meadows (24/0)

All 69 cells looked at. One finding, medium, for the decorator: **Valkurm Dunes stands on the map twice**. The decorator named the vortex under an id of its own, and compose draws the name from exits.json as well, with a long leader out to the sea.

What the ticket asked for:

- **High hills (#277)**: done. All 85 hill stencils are high-hill (68, 4 and 13 of the three kinds); no hill or mountain stencil is left.
- **Banner (#411)**: done, at full size on empty paper above the exits. `svgq.py banner` says that it covers nothing.
- **river-name-beside-river**: followed. The name stands south of the river in E-8, clear of the bank and of the way.

## Routes

- Misareaux Coast (E-6) to the west meadow (F-7), over the ramp and the bridge (F-8, E-8) to Tavnazian Safehold (E-9): open, nothing raised.
- West meadow (F-7) round the inner hill by G-6 and H-7 to H-8: open both ways. The north end of G-6 is a closed dead end.
- H-8 by the narrow way to the lagoon meadow (I-8), and on through J-9 to the south-east valley (K-9, L-10): open. The ramps in I-9 and J-9 are clear.
- J-8 through the dashed tunnel to the north-east valley (K-7, J-6): both mouths open. The valley is closed at its head.
- K-9 north to the vortex (K-8): the way ends in a dashed dead end. Its name stands there twice; raised.
- I-9 to the bay valley (H-9, H-10), over the bridge (G-9) to the other Tavnazian Safehold (F-9): open.

## What the checks list, and why it is no finding

- **Loose ends (33)**: ends of ledges at ramps, of river banks, cliff lines and coast that taper out or fade as they should.
- **Doors _0o0 and _0o1**: they stand on an inner wall of the hut in front of a strip nobody walks into. At this size that wall would be a blot.
- **Drops**: of the five with no line, three are the lookouts, one is at a tunnel mouth, one is a step of 1 yalm. The rest have a line just off.
- **Labels**: only an empty corner of the box of Sea of Zafmlug meets the island. The grid line at y 832 runs between the two lines of Leremieu Lagoon. The name beside the vortex and high-hill-66 only touch with their boxes.
- **No red arrows at the ledges**: stops.geojson has no drop at any of the five.

## What I am unsure of

- **The id**: from svgq.py I take it that a label in labels.json with the id of the generated name takes its place. I could not run compose to see it.
- **Fewer hills**: the decorator left out six hills of the game map for want of room. The ranges can still be recognised, so I raised nothing.
- **Banner**: its upper line is very faint at the right. The stencil is drawn so.
- **Trees**: the game map draws more than this map, most of all on the west meadow. The stencils are much larger than its trees, so I raised nothing.
- **Lookouts**: lookout-2 and lookout-3 stand very close to a ramp; the ramps can still be seen.
