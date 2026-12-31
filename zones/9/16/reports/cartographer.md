# Pso'Xja 9/16, r0: the corridors end at their portals

**corridors-fade-behind-portals** (Bev, after Akaden), done as written:
- The bend that joined the two east corridors is off, floor and walls.
- Both corridors are drawn in full up to their portals at x 1136, floor and both side walls (y 851 to 877 and y 915 to 941).
- Behind each lies a piece of floor on the context layer, x 1136 to 1184, with `data-covered="no"`. In the preview both corridors fade out there with solid sides.
- The coloured waves are the decorator's; the handoff says where they go.

The four side walls carry the ids of today's traced lines (`wall-tf0747`, `wall-t60b46`, `wall-t8e44c`, `wall-t1439c`) in place of the two old lines round the bend. They run straight to x 1136. The traced lines slant inward over the last 3 px, along the half pillars at the portals; that is left out.

The floor is now two pieces, as the bend was the only link between them. Everything else is as it was, also the small room in H-7 and the pit.

**What follows from it:** the south-east room, its corridor and the balcony have no way to the rest of this map any more. `svgq reach` therefore calls exit z09w not reachable; the handoff (`portal-ends-drawn`) marks it as meant. The room keeps full lines, as floor with an exit counts as reached (F-03).

Checks: lint and drops are OK, reach is OK but for the place marked as meant. The door _i9i is still called narrow: its box is wider than the bridge (handoff `lift-platform`).

Unsure of:
- **The lift's tone.** The preview shades the lift's platform slightly darker towards the east. The last run's drawing gives the same in today's preview, so it does not come from this change. The cause may be the shaft in the height data, but I did not look into it. The platform should have one even tone.
- **The way into the south-east room.** The data has an arrival there (z09z). I did not test in the game that people come in by it.
- **The pit**, as before: whether a player can drop into the shaft was not tested in the game.
