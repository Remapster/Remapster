# Report: 86/15 Everbloom Hollow, regeneration run, round r0

**ticket-2026-12-31, carried out.** The brief's table "Hollows with water" lists all six places, each as deep water, and no ice or snow lies over them: the texture shows dark sand with plants. They are ponds now. I cut the floor out of them along the edge that the floor data and the texture share.
- (992, 976) and (1012, 1000) lie in the big cavern. People walk round them.
- (1000, 856), (940, 1128), (1304, 936) and (1320, 980) lie across tunnels, from wall to wall. The tunnel walls run on beside the water and no line goes across, so the ways stay open.

The floor is five pieces now, as the ponds in the tunnels part it (`floor-1`, `floor-6` to `floor-9`). Seven walls have an extra point where a shore meets them, which moves them by 0.3 px at most. Nothing else changed.

**Waits for the decorator.** The six ponds have no colour yet; until then they show as bare paper. Their points are in the handoff.

**Changed on purpose**
- I drew no wall line round the two ponds in the cavern, though W-12 asks the cartographer for a closed one. The remark wants the way over them open, and the three side caves have their thin edge from the decorator too.
- The rows of the table at (1014, 845), (1332, 969), (928, 1113) and (944, 1139) are the burrows beside the four ponds in the tunnels. They stay left out (W-07).

**Kept from the earlier runs**
- The three side caves are ponds (F001), with soft shores (F003) and pale walls round the two large ones (F004).
- The narrow burrows are left out. The south-west tunnel is floor with walls, not a room. The boulder has three ledges and is open at its ramps.
- Drops still listed by `finish` are steps in the sandy ramps, feet of the rock walls and burrows, and the rims of the new ponds. They have no line.

**Unsure**
- Whether people can wade through the four ponds in the tunnels. The floor data calls them deep water and has no floor in them, and they are the only way to three of the four passages: 86/9, 86/11 in the east and 86/14. I drew them open, as the remark says. A look in the game would settle it.
- The four passages: in the 3D views a rock face closes each, and the game map closes the ends too. They are open here because the brief lists them.
- Whether the boulder's ledges are wanted, as the game map does not draw it.
