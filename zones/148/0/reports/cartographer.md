# Qulun Dome, map 148/0, rounds r0 and r1

## Round r1
- F001, fixed: a ledge line now runs across each of the two tunnels beside the north-east hall, at y 877 on the way to exit z442 and from (1242, 870) to (1251, 865) before door _441. The rock faces rise 1.3 to 1.7 yalm, wall to wall, with no ramp. In r0 these two traced lines were left out by mistake. The rest of the drawing is unchanged.

## What is drawn
- One storey of cave, all natural ground and natural walls, in two separate halves.
- West: the tunnel from exit z444, the round chamber, door _440 and the great hall. The game map leaves most of the hall blank; its shape comes from the data.
- East: the north-east hall round the pond, the tunnel to exit z442, door _441, the idol chamber and the tunnel to exit z440.

## Done on purpose
- The huge bone in the west hall is a barrier on both sides, with the gap at x 793 to 808 open. Its inside is plain floor.
- The pond is left out of the floor. Its bank is the decorator's.
- The floor behind door _441 is open cave with walls, not a room: people walk through it to exit z440.
- The ways past the exits end where the game map ends them. The branches and bends the data has beyond are left out.
- Traced lines across the ways at both doors are left out. So are those inside the bone and round the crystals near (781, 1097).
- The lowest tone height is set to -52.5, to give the east half one even tone.

## What the checks still say
- `reach`: exits z440 and z442 are not joined to z444, nor to each other. The data has it so: two halves, and the pond between.
- `drops`: 10 beside walked floor have no line. The tallest is the tunnel's wall past exit z440, which is not drawn that far. The others are the hall walls' sloping foot, bone splinters, crystals and a small thing in the idol chamber.

## Unsure
- The walkable data runs on across both ledges, though the full rise is over the climb of 1.0. At the sides (x 1179 to 1180, and x 1249) the rise is split into two steps of 0.6 to 1.1 yalm within about 0.6 yalm, which may be why the walkable data runs on across both. If players can walk up after all, the ledges stay as low steps but the red arrows would be wrong.
- Whether players can wade through the pond. The walkable data says no.
- The door openings are 8 px, between the hole in the rock (about 6.5) and the game's door box (10).
- The markers zone_1, zone_from_3 and zone_to_2 lie past the drawn ways or in their faded ends.
- The preview shows a very faint line across the floor where the ways past z440 and z442 begin. The two floors share their edge exactly, so it comes from compose.
