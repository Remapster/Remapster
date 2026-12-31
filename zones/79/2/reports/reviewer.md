# Review r0 of map 79/2, Caedarva Mire (regeneration ticket #1051, entrance signs)

All 108 cells asked for were looked at. Four new findings, two of them medium and both for the decorator, so the map goes back once. F005 stays open, F011 is fixed.

## What the ticket asked for

- **The signs are there**: z27g (3), z27e (5), z27a (9) and z27c (5) each end at a bracket with a number, and one box in the top left names Arrapago Reef. The top right has islets and a coast, so the box stands on the free side. The old names and mapgen's own arrows are gone.
- **What a role has to do for them**: the decorator takes out the hand-drawn arrow of z27c (medium) and moves the bushes that run under the 9 or touch a sign (low).
- **For compose**: the sign 3 stands on the bend of its way and opens to the south, not toward the way (low).
- The two ways to Alzadaal Undersea Ruins keep their names and arrows: they are fewer than four.

## Also found

- The runic portal to Aht Urhgan Whitegate in I-9 has no name (medium, decorator). The rule for it, N-02, is of 2026-12-30.

## Routes

- z27g (3) to z27e (5): G-6, F-6, F-7, G-7, G-8. Tunnel, two one-way drops, tunnel. Clear; the sign 3 is turned away from its way (raised). Both arrows lie on drops that stops.geojson has.
- z27a (9) to z27s (Map #7): H-8, G-8, G-9, G-10. Over the drop at one-way-3, then south past the springs to the tunnel. Clear; bushes under the 9 (raised).
- z27a to z27q (Map #12): H-8, H-9, H-10, I-10. Tunnel, east basin, tunnel. Clear.
- z27c (5) to the west basin and G-10: G-9, F-9, G-10. Clear; the lone arrowhead north of its sign reads as a way on to z27e (raised).
- G-10 to H-10 by the short tunnel: clear, both mouths open.
- H-10 to the camp: I-10, I-9. The narrow way north is open to the tent; nothing says that a portal leads out there (raised). The tunnel west of it fades out without a name (handoff periqia-door).

## Open

- **F005** (compose; O-1, O-13): the coasts wall-2 and wall-7 fade away with the sea.

## What I am unsure of

- **Who places the portal's name**: the decorator's guide says that mapgen places names with an id teleport. itself. None is in labels.json here. It may come with the decorator's next run.
- **Why the sign 3 is turned**: its place and angle are the same as the anchor and arrow angle of the label of z27g in labels.json. That it takes them from there is my guess; the other three signs do not match their labels.
- **The remark g9-drop-arrow** says to change nothing else on the map. I read it as meant for that one correction, not against the signs decided a day later.
- **5 for both z27c and z27e**: nothing in this folder shows whether both lead to map 5 of Arrapago Reef.
- **The drops in F-6 and F-7**: heights and the simulated walker agree that people get down and not back up. No test in the game is known to me.
- **The ground south of the basin in G-10** is left out; the simulated walker calls it out of reach.
- **Coasts under the lettering of the game map** (L-3, M-3, J-7, K-7) are partly a guess.

## What the checks print, and why it is no finding

- labels: they still count the names of the four ways to Arrapago Reef, which the finished map no longer shows. The two names of Alzadaal Undersea Ruins and The Arrapago Islands lie over water; the land has no room, or the name is that of the islands as a whole.
- reach: z27e, z27g and the middle basin are joined to the rest by drops only (handoff nw-island).
- doors: _273, _278 and _279 open into covered ways, whose sides the check takes for walls. _271 is a gate people pass through. _274 and _275 are lids in the ground.
- lint: coasts that run out at the frame, and ledges that end in the open.
- drops: the tallest, 4.3 yalm at 841,1256, is at the spring in G-10. I did not go through the rest of the list one by one.
