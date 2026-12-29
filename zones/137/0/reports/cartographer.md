# Xarcabard [S], 137/0: cartographer, round r0

First drawing. There was no feedback and there were no findings.

## What I drew
- The floor follows the walkable floor, simplified, with its walls along the same edge. Most wall lines were made from that edge, so many carry new ids although a traced line runs there.
- The ledges between the upper fields, the snowfield and the west terraces follow the traced lines.
- Crevices on the west terraces: closed pits, no floor inside.
- Tunnels: covered ways with dashed sides.
- Outer cliffs, crater and round hill: paler lines, from the height map and, where that is cut, from the game map.
- Seven camp walls, two towers and the fort at I-6: plain built outlines.
- Beyond z3t0 and z3t2: a short way on.

## Left out on purpose
- Small rocks and tree trunks; the raised foot of the castle gate; the posts of the gate at _3t0.
- The second, inner line the game map draws on some plateaus, such as at H-7 and I-8.
- Cliffs over the northwest terraces that show in the pictures but not on the game map.

## Unsure
- Where the two ways under rock, at (944, 1219) and (1265, 831), begin and end: read from the gaps on the game map and seen in 3D, not measured. The mouths of the blind tunnels are read from the pictures.
- Whether the crevices should be filled as pits or left as bare paper.
- Two short ledges on the snowfield, at (1058, 1039) and (1101, 1063): low snow banks, 2 to 4 yalms.
- Cliff pieces taken from the game map are good to a few px.

## Checks
`svgq.py finish` still lists open ends (cliffs and ledges that end in the open), small drops at rocks and camp walls, and door _3t0 as having no line. Both exits are reached.
