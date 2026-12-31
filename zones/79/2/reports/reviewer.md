# Review r1 of map 79/2, Caedarva Mire (regeneration ticket #1051, entrance signs)

The 33 cells asked for were looked at. The two medium findings of r0 are fixed. Only low ones are left: one new for the decorator, one new for compose, and F005 and F014 for compose.

## What the ticket asked for

- **The signs are there and stand free**: z27g (3), z27e (5), z27a (9) and z27c (5) each end at a bracket with a number, and one box in the top left names Arrapago Reef.
- **What a role had to do for them is done**: the hand-drawn arrow of z27c is gone (F012), and the bushes have made way (F013).
- **Small things that came with it**: bush-23 touches the coast in F-8 now (decorator), and the 5 of z27e has moved below its bracket, right above the other 5 (compose).

## Also done

- The runic portal in I-9 has its name, Aht Urhgan Whitegate, with a leader (F015).

## Routes

- z27g (3) to z27e (5): G-6, F-6, F-7, G-7, G-8. Tunnel, two one-way drops, tunnel. Clear; the sign 3 is still turned away from its way (F014). Both arrows lie on drops that stops.geojson has.
- z27a (9) to z27s (Map #7): H-8, G-8, G-9, G-10. Over the drop at one-way-3, then south past the springs to the tunnel. Clear; the 9 stands free now.
- z27a to z27q (Map #12): H-8, H-9, H-10, I-10. Tunnel, east basin, tunnel. Clear.
- z27c (5) to the west basin and G-10: G-9, F-9, G-10. Clear; the lone arrowhead is gone. Its 5 and that of z27e stand one above the other (raised).
- G-10 to H-10 by the short tunnel: clear, both mouths open.
- H-10 to the camp: I-10, I-9. The narrow way north is open to the tent; the name and leader at the tent say where the portal leads. The tunnel west of it fades out without a name (handoff periqia-door).

## Open

- **F005** (compose; O-1, O-13): the coasts wall-2 and wall-7 fade away with the sea.
- **F014** (compose; G-6): the sign 3 stands on the bend of its way and opens south.
- New, low: bush-23 at the coast (decorator; F-8); the two numbers 5 (compose; G-8).

## What I am unsure of

- **The portal's name** is written by hand. If mapgen adds one of its own with an id teleport., the name would stand twice (handoff portal-name).
- **Why the 5 of z27e moved**: perhaps because bush-10 stands nearer to its old place now. I only see that both changed in the same run.
- **Why the sign 3 is turned**: its place and angle are the same as the anchor and arrow angle of the label of z27g in labels.json. That it takes them from there is my guess; the other three signs do not match their labels.
- **5 for both z27c and z27e**: nothing in this folder shows whether both lead to map 5 of Arrapago Reef.
- **The drops in F-6 and F-7**: heights and the simulated walker agree that people get down and not back up. No test in the game is known to me.
- **The ground south of the basin in G-10** is left out; the simulated walker calls it out of reach.
- **Coasts under the lettering of the game map** (L-3, M-3, J-7, K-7) are partly a guess.

## What the checks print, and why it is no finding

- labels: they still count the names of the four ways to Arrapago Reef, which the finished map no longer shows; so Aht Urhgan Whitegate does not lie on the name of z27a, and no arrowhead lies on bush-10. The two names of Alzadaal Undersea Ruins and The Arrapago Islands lie over water; the land has no room, or the name is that of the islands as a whole.
- reach: z27e, z27g and the middle basin are joined to the rest by drops only (handoff nw-island).
- doors: _273, _278 and _279 open into covered ways, whose sides the check takes for walls. _271 is a gate people pass through. _274 and _275 are lids in the ground.
- lint: coasts that run out at the frame, and ledges that end in the open.
- drops: the tallest, 4.3 yalm at 841,1256, is at the spring in G-10. I did not go through the rest of the list one by one.
