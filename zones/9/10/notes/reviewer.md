# Review 1, map 9/10

No findings. Unsure of:

- About half the plan (west rooms and loop, east and south-east rooms and loop, west room of the south wing with the passage to the glacier) has no geometry in the data. It can only be checked against the game's map, which it fits within a few px. In 3D the three arches at (896, 1056), (1152, 992) and (1024, 1184) are open with nothing behind them.
- `hall-ring` closes the round hall's circle across its four passages with thin brown lines, as the game's map does. A player might take them for thin walls; I accepted them because the lighter colour and width set them apart.
- Where the passage walls meet the hall's circle, square line ends stick out 1 to 2 px. It shows only at high zoom, so I did not raise it.
- The label Beaucedine Glacier has no link: `exits.json` is empty. If the zone id should be there, the exits data needs it.
- The game's map has a title banner and a compass that `map.svg` does not. I took them for ornaments added outside this pipeline's roles.
