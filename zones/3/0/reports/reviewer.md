# Review r0 of map 3/0 (Manaclipper)

No findings. All 62 cells were looked at, and the whole map was compared with the texture and the height map. The game has no map of this ship to compare with.

Remark platforms-closed is followed: both boarding platforms are closed at their outer ends (x 492 and x 1556 px) with the same line as the rest of the deck, and the way from the deck onto them is open.

What the checks flag, and why it is no finding:

- lint, wall-3 at (931, 570) and (1117, 570): these ends stand on the corners of the cabin's outline.
- doors, _030: it lies under the open deck, with no wall near it.
- reach: the map has no exit in the data, so every part counts as an island. The handoff no-exits says so.
- decor-check, 8 times: the beams lie over the rail in the game too, and their outlines close it.

What I am unsure of:

- The cabin is drawn closed and pale. In 3D both its doors (about y 723 px) are shut, with a sign on the outside, and the walkable data has no path in. Whether the game ever opens them the data cannot say. If it does, the cabin needs a gap at each door and full-strength lines.
- The ticket names zones/3/0/settings.json, which is not in my sandbox. I could not check whether its change is in this map.
