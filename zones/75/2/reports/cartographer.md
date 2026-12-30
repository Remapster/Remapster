# Map 75/2, round r0 of the run for ticket #323

F004 is fixed: the curved ends of the two north halls are now drawn as parts nobody can reach. Nothing else in the drawing changed.

## Changed
- The outer walls of the two window terraces, wall-1.2 and wall-56.2, have half their opacity (F-03). For this wall-1 and wall-56 were split where they meet the ledges; no point moved.
- The ledges and the walls of the halls keep full strength. The floor of the terraces stays, as F-03 says and as the game map draws it.
- The handoffs west-terrace and east-terrace now say that nobody gets down, and that no red arrow belongs there.

## Why
- The terraces lie at -8.5 yalms, the balcony at -3.6 and the hall at -4.0.
- stops.geojson has an unseen wall along the whole edge, both ways, and reachable.geojson leaves the ground out. The 3D view shows no stairs or ramp.

## Left as it was
- One line stands for the two wall faces at each doorway, on the face of the chamber. The door check therefore finds no line at eight of the ten doors; the openings are there.
- The loose ends lint lists are the sides of doorways.
- Blind niches, pillars, raised floor ornaments and the posts of the teleporters have no line.

## Unsure
- That nobody gets down comes from the data. Nobody has tried it in the game, as far as this folder says.
- F-03 leaves it to an editor when the data gives no way to a part but the game map draws it as floor, as here. The ticket and F004 both take it as out of reach, so it is drawn so. If the editors want the floor itself to look different or to go, that needs a remark.
- In the preview the pale wall has a dark nub, under 2 px, at (843, 834) and (1205, 834), just above the join with the hall's wall. compose adds it as the end cap of wall-1.1 and wall-56.1; the drawing itself ends at y 836. It hardly shows at normal size, so it is left.
