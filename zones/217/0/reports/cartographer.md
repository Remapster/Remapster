# Abyssea - Vunkerl (217/0), cartographer, r1

There were no remarks. r1 had one finding, F001, which is fixed. The drawing is that of the original (83/0), changed only where the game differs.

## Changed

- **Four gone exits** (rows 24 to 27: D-10, E-7, F-4, J-12): the floor past the exits is out. Each covered way ends at the lid that closes it, with a line of its own class across, as people can still walk that far.
- **Closed gate in K-5** (row 17, F001): the map ends at the gate wall. The way and the tunnel behind it are out, and the wall joins the cliff at both ends.
- **I-11** (row 9): the ledge ran unbroken from wall to wall. The new tile has a grass ramp there, about 6 yalms down over some 30, with no step over 1 yalm. The ledge is now two pieces, one on each rock end, with a gap of about 11 px.

## Left as it was

- The other rows of the table: small things and the ground under them. No wall or floor in the drawing changes.
- The lighthouse and the shore in the north-east, as the approved original has them.
- The three dead-end tunnels in H-4, F-6 and H-13.

## Unsure

- **I-11**: the ends of the two ledges are set by eye, where the rock fades into the slope.

## Checks

`svgq.py finish`: reach and doors are fine. Lint names the two open ledge ends in I-11, which are meant. The drops check still lists 576 drops beside walked floor that the original's list lacks, the tallest 7.6 yalms. I looked at its tallest entries, not at all of them: most lie at the gates and on the cliff faces.
