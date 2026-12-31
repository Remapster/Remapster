# Report of the decorator, 5/102 Uleguerand Range, rounds r0 and r1

There were no remarks and no findings, and this map has no game map. I worked from the texture and height maps, the 3D view and the data.

## Done
- One-way arrows at the five steps of about 1.7 yalms: ledge-1 (1360, 699) south, ledge-2 (1061, 1104) west, ledge-3 (1104, 955) south, ledge-4 (1552, 987) south, ledge-5 (1349, 1360) west. The directions are those of the data and of the cartographer. I looked at ledge-3 in 3D from below: it is a rock step.
- Took out the label Xarcabard: its exit is on the surface, on map 5/0. compose still draws it, see below.

## Left out on purpose
- Water, stairs and landmarks: the pictures show none, only bare ice tunnels.
- The small ice flowers and icicles in the tunnels: too small for the map, and nobody finds the way by them.
- An arrow at the shaft at (1231, 654): it is a hole from the surface.
- Names of the caves: no source has any.

## Unsure, or not solved
- **Bearclaw Pinnacle.** Six ways lead there, so mapgen should draw signs (E-12), and I left the labels alone as told. My preview shows no signs, but the names, over the tunnels and over each other. If the finished map looks like that, it is not fit to go out, and the labels need placing by hand.
- **Xarcabard** comes back through compose from exits.json. I cannot stop that from my files.
- The five arrows are at the smallest size allowed and still nearly fill the tunnels.

## Round r1
- The cartographer changed only the west cave. None of my shapes or labels touch it, and I looked at it in the preview: it needs no decor. decor.svg and labels.json are the same as in r0.
- Corrected my handoff: three entries were marked as meant. The box of bearclaw-signs was so large that it took over reach reports it had nothing to do with. The marks are gone; the reach report is still clean, through the cartographer's entries.
- Still open, with other roles: the signs for Bearclaw Pinnacle (F001, compose) and the name Xarcabard (F002, data). My preview still shows both faults.
