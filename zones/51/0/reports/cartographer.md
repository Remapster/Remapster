# Wajaom Woodlands, map 51/0, round r1

## Changed in r1

- **F003**: the floor behind the zone lines of the tunnel to Halvung and of the one at (512, 1136) ends on the land.
- **F006**: the floor's edge runs in loose bends where the data ends inside the land.
- **F007**: the coast no longer follows the data's squares. Islet and Giwahb headland are drawn by hand after the game map. 23 ledges were trimmed at the new floor edge or led on to the new shore.
- **F012**: main floor 14, highest 44 yalms. The 20 and 40 of the finding are too close for mg tone.
- **F013**: the three lines on the edge of the picture are out.

All other ledges are as in r0.

## What is drawn

- **Floor**: all the ground the data has, also the high ground the game map leaves out. The sea in the northwest and the four ponds are cut out.
- **Ledges**: the edges of the sunken ways and hollows. Each is a step of about 2 yalms or more. The traced lines have them only in pieces, so they were measured on the height map at full resolution and simplified. They match the hollows of the game map. Nearly all traced lines are therefore replaced, not copied. The lines were made with a script from the heights, then checked on the pictures; it did not put a line on every floor edge.
- **Gaps in the ledges** are the places where the height map lets people up or down.
- **Coast**: from the game map. It swings round the data's ground where that reaches past it, and follows the data in the northwest bay. The far shores are drawn by hand from the game map.
- **Tunnels**: 14 covered ways, open at the mouth, up to the zone line and a little way past it.
- **Al Zahbi and Bhaflau Thickets**: the ways run on past the exits and fade.
- **Watchtowers**: three octagons. The eastern one has a door and is a room, open to the west.

## Left out on purpose

- The tops of the ruin arches, single trees, and short inner terraces under 34 px that join no other line.
- A wall where the ground only stops because the data ends.
- Openings for the doors _1f1 and _1f2, which stand at rocks.

## Checks

- `svgq.py reach`: all 16 exits can be reached. It still lists islands: closed high ground, small shelves at the edge, the towers. Hazklah Islet is meant.
- `svgq.py lint` lists many loose ends. Most are ledges that run out where the slope gets gentle.
- `measure.py drops` still lists about 2000 drops, most of them short. The missed stretches over 30 px were looked at by their place, and four were added. The rest of the list was not gone through one by one.

## Unsure

- Whether players really get up on the high ground. The height map says so, but nobody tried it in the game. If they do not, the ways alone should be floor.
- Some closed plateaus may have a way up that is narrower than about 1 yalm in the height map: (960, 1500), (1630, 900), (1250, 1300), (765, 560). The surveyor's data counts them as reached.
- The new floor edge shows up to about 20 px of ground the data does not have. Between floor and shore it can be a little more.
- The east end of the ledge at (795, 1625) was opened by hand. The step there is about 1.5 yalms, just over the climb, and it is the only way on foot to the southwest and its Mamook exit at (600, 1745).
