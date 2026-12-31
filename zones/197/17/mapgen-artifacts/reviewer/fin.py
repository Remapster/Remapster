import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the ring, the middle chamber, the western tunnels and the north-east passage as the game map has them, and now the way east to its end: tunnel, door, hall and closed round chamber. The free rocks have closed outlines with bare paper. Every way is open, walls are whole, and nothing was found to change."
d['remarks']={"cartographer:round-chamber-whole":"followed"}
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 197/17, Crawlers' Nest

No findings. All 21 cells were looked at, 19 of them beside the heights, the texture and the game map; for the way east past x 1280, which those pictures do not have, 3D views of the whole zone were used. Lint, reach, doors, labels and leaders are clean.

- **Remark round-chamber-whole:** followed. The points of tunnel, hall and chamber are those it gives, the fading piece is gone, the door is a plain opening, and the chamber is closed but for the hall.
- **Free rocks:** 3D views of the eight pillars and of the two rocks in the chambers show rock standing on the floor, with ground to walk on round it. The other eight, boulders in the ring, were judged by the data and the surveyor's list, not by a view of each.
- **Drops:** the check lists 44 places without a line. For 39 a drawn line runs just beside. Of the other five, three were viewed or lie at web on the ground, (1055,861), (1015,899) and (1212,1105); (1055,854) and (460,945) lie at the wall's foot. None is a ledge people meet.

## Routes

- Ring, all the way round (G-7, H-7, I-7, J-7, J-8, J-9, I-9, H-9, G-9, G-8): open, with room to pass every rock.
- Ring to the passage to 197/15 (I-7, I-6, J-6, J-7): open, fades out at its end. It stops short of the ring's wall and does not look joined to it.
- Ring to the round chamber in the east (J-8, K-8): open through door and hall, and the chamber is plainly a dead end.
- Ring to the middle chamber (H-8, I-8): open, a dead end with a closed wall.
- Ring to the western end chamber (G-9, F-9, F-8, E-8, E-7, D-7, C-7): open through the small chamber and the round chamber, a dead end with a closed wall.

## Unsure

- **Machine in the round chamber:** the shape agrees with the 3D view, but it is only about 17 by 20 px, so at normal size a player may not know what it is. The remark does not mention it, and map 197/14 could not be compared from here (Z-01).
- **Bays of the ring:** the wall runs behind a strip of rock 9 to 10 yalms up, so the floor looks 2 to 3 yalms deeper than people can walk. The game map draws it the same way.
- **North-east tunnel:** it climbs about 16 yalms, but its tone hardly changes, so nothing on the map tells the player that it climbs.
""")
