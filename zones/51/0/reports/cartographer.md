# Wajaom Woodlands, map 51/0, round r0

## Changed

- **cartographer:broad-ways**: the floor and all inner walls are drawn anew. Only the ways, hollows and pockets are floor, with closed walls. All other land is plain and has no ledges. The ways of the game map were the guide.
- **F014**: fixed. The land south of the Al Zahbi road is plain now, so the rectangle is gone.
- **Tone**: main floor 22, highest 52 yalms. With the 14 of the last run the northern ways were paler than the bare land.

Coast, tunnels, watchtowers and pond outlines are as before.

## How the edges were found

- The ways are sunken: mostly a bank of about 2 yalms runs along them. The walls follow it.
- In some places the ground beside a way is level. The 3D shows a dense hedge there in the places looked at, and the picture with its trees shows woods beyond it. The line stands at the hedge or, where that is loose, about where the game map has its edge.
- The split was worked out by a script from the banks, the tree cover, the game map and points set by hand, then checked on the pictures.
- Check: all 18 harvesting points of the brief lie on the drawn ways, none on the closed land.

## More than the game map shows

- The sunken way from (715, 1455) by (800, 1540) to (710, 1640), and its branch to the pond at (880, 1427). The game map has only two pockets of it.
- The way from the middle to the eastern watchtower goes through.
- The pockets at the tunnels z1fg (830, 1230) and z1fu (665, 1700).

## Left out on purpose

- The wooded high ground and the narrow strips beside the ways, though walkable.geojson counts them as floor.
- The clearing at (845, 1125): open, but steep banks shut it off on every side.
- The tops of the ruin arches.
- Openings for the doors _1f1 and _1f2, which stand at rocks.

## Checks

- `svgq.py reach`: 14 of 16 exits are joined. z1fg and z1fu are pockets reached from their tunnels.
- `svgq.py lint`: 8 loose ends, all on the far shores and meant.
- `measure.py drops` lists about 1600 drops with no line, as the closed land has none now. They were not gone through one by one.
- walls.svg was not in the folder this time, so no traced line could be compared.
- The style of Bhaflau Thickets 52/1 was not looked at: it is not in the folder. Its description in the remark was followed.

## Unsure

- Whether the hedges really stop people. They look closed, but the data has no wall for them and nobody tried it in the game. The least certain edges, on level ground: west of (1150, 960), south of Giwahb Watchtower, west of (530, 1450) and at (1030, 1580).
- Whether people can drop from the Mamook clearing over ledge-1 into the hollow north of it. A red arrow is left to the decorator and the editors. *Added 2026-12-29: settled by tries in the game client, at the request of Akaden. People drop there and cannot get back up, and the decorator's red arrow shows it.*
