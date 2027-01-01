# Eastern Altepa Desert, 114/0, regeneration, round r0

## This round
- F007: the east end of the middle court is closed by a ledge round the fallen stone platform (ledge-8). People can drop out there, not get in.
- F008: a ledge across each of the two tunnel mouths of that court (ledge-9, ledge-10). The steps below them are broken off.
- F010: the five sand pits are marked as pits, and floor-1 has a hole under each.
- The ticket (F006): the leader in H-8 and the north arrow in I-5 are not in my files. I changed nothing for them.
- The rest of the drawing is unchanged. There are no remarks.

## Moved or left out on purpose
- The ledges at the tunnel mouths stand about 3 px from the real edge of the landings, which are too small to draw.
- Ground outside the cliffs is left out, though the data counts it as walkable: the data gives no way there, and the game map ends at the cliffs.
- Three tunnels are shifted by up to about 10 px, so that their dashes do not lie on a cliff line. The three natural mouths and the court gates are wider than in the data.
- The closed stub south of the middle court, the pond's edge, the tent and the boulders are not drawn. The last three are for the decorator.

## Checks
- `svgq reach`: the middle court, exit z366 and the west tunnel's end are reported as cut off; each has a handoff that says why.
- `svgq lint` lists 25 loose ends: cliffs that run on outside, open ends of the other courts, and one side of the north tunnel.
- `measure drops` still lists many drops. I read only the tallest this round; they lie at the tunnels past the exits, under the cliffs.

## Unsure
- The three new ledges rest on the data's unseen walls and drops and on the 3D views. Nobody has tried them in the game. If people can get into the middle court, all three are wrong.
- Until the decorator sets the red arrows, the two tunnel mouths look walled up.
- Whether the five pits should show: the game map leaves them out.
- The floor in the courts is drawn as natural ground because sand covers it; it could also be laid floor.
