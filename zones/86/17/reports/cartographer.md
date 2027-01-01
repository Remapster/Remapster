# Everbloom Hollow, 86/17: cartographer, round r0

## The remark ticket-2026-12-31: carried out at all three places
- I checked it first. The brief's table of hollows with water lists all three, each as deep water, and the floor data leaves them out with terrain 9 alone set as water. So they are not shallow water.
- (1176, 1044), (920, 1064) and (856, 1112) are now ponds from wall to wall: the floor is left out of them. The decorator fills them.
- The way over each stays open. Only a light shore line, as where players walk into water (S-04), lies on both sides: wall-2 to wall-7. The cave walls run on past the ponds.
- floor-1 therefore has four parts now.

## Finding F001: fixed
- The shores of the north-west basin and the north-east pond have more points and bend softly. Their ends on the walls are the same. The decorator's water there must follow.

## Left as it was
- Apart from a few added points where the shores meet them, the walls, and all passages and doors.
- The brief lists three more hollows with deep water, at (1191, 1054), (906, 1075) and (844, 1097). They are narrow burrows in the cave wall beside the ponds. The game map does not draw them and the remark does not name them, so the wall runs past them (W-07).

## Checks
- `reach` and `doors` are OK.
- `lint` names four loose ends: the wall ends at the basin and the north-east pond, meant.
- `drops` lists 13 beside walked floor without a line, the tallest 1.8 yalm. By their positions they are rock steps and rock at the foot of the walls. I did not look at each one in 3D.
- The four lines of unseen walls lie in the basin, in the north-east pond, at the burrow near (1182, 1050) and at the low bench near (875, 1024). None closes a way, so none has a line of its own.

## Unsure
- W-12 asks for one closed wall line round a pond, the remark for no wall across the way. I followed the remark, with light shores.
- The three burrows: W-12 could be read so that they are water too. An editor can decide.
- Neither the 3D view nor the game map shows water in the three ponds. They rest on the data alone.
- The data calls the water deep and gives no floor in it. That people walk on through it is taken from the remark and the game map.
