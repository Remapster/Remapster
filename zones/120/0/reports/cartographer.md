# Sauromugue Champaign, 120/0, round r0 of the regeneration run

## Remarks
- **cartographer:terrace-cliffs-unbroken**: done. Each of the 19 cliffs is one unbroken line from end to end. The old pieces keep their ids and their shape. 61 new pieces, ledge-300 to ledge-360, fill the gaps and add the missing sides, such as the north sides in K-8, K-9 and L-8. All of them were compared with the cracks in the height map.
- **cartographer:crystal-chain-walls**: done, but for the ids. compose refuses `chain-wall-1` as the id of a wall, so that is the id of its group, and the walls are wall-300, wall-301 and wall-302. The gap between the first and the second ridge is open.

## Small departures from the remarks' points
- Cliff 1 runs on by 5 px to end on the first ridge, at (909,885). Its piece above the old wall in G-6 lies 1 px further north, as compose joined the two otherwise.
- Cliff 13 ends at the rock, at (1052,976), not inside it at (1058,975).
- Cliffs 15 and 16 are cut where they meet the south ridge and go on behind it.
- Where the remark's points and an old piece differ by a few px, the old piece stays.

## The ticket's reasons
- The exit names (#92) and the banner (#411) are the decorator's. Nothing in the drawing was changed for them.

## Closed off now, on purpose
- The shelf before the eastern way to Garlaige Citadel (exit z3c8): reached only through the Citadel, as the remark says.
- A pocket in I-9 between a cliff and the south ridge: people can drop in and out.
- The terrace in I-10 east of the south ridge: nobody gets onto it.

## Unsure
- Whether the terrace in I-10 should be floor or bare paper (F-05). It stays floor; the handoff asks the editor.
- From earlier runs, not looked at again: the coast's position, read by eye from the game map, and the width of the arches in the south rampart.

## Checks
- `lint` lists free ends: cliffs that run out into a slope, ridges, old walls, fort gates and the coast.
- `drops`, in the box of the terrace remark: the drops of 2 yalms and more still without a line are fort walks, wall tops, crystal and loose rocks or logs. No cliff is among them.
