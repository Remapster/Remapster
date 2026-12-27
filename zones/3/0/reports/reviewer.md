# Review r0 of map 3/0 (Manaclipper)

No findings. All 62 cells were looked at, and the whole map was compared with the texture and the height map. The game has no map of this ship to compare with.

What the checks flag, and why it is no finding:

- lint, wall-3 at (931, 570) and (1117, 570): these ends stand on the corners of the cabin's outline.
- doors, _030: it lies under the open deck, with no wall near it.
- reach: the map has no exit in the data, so every part counts as an island.
- decor-check, 8 times: the beams lie over the rail in the game too, and their outlines close it.

What I am unsure of:

- The cabin is drawn closed. That rests on the walkable data, which has no path into it, and on the surveyor's handoff. I did not look at its two doors in 3D. If players can go in, it needs a gap at each door (about y 723 px) and full-strength lines.
- The gangways end in a straight edge where the data's floor ends. The style guide asks for a fade only past an exit or passage, so I left it.
- The ticket names zones/3/0/settings.json, which is not in my sandbox. I could not check whether its change is in this map.
