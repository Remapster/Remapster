# The licence of the art

Remapster has two licences. The code is under the Apache License 2.0, in the file `LICENSE`. This one is for the art: the maps, the markers, the paper, the themes and the map data.

Files and folders are named here as they are in the repository on GitHub. In the packages of the addon the licences are `LICENSE.txt`, `NOTICE.txt` and `ART-LICENCE.txt`.

**All rights to the art stay with the editors of Remapster, Akaden and Spalose.** You may use it as the project publishes it. For anything else, contact the editors first.

## What is art

| what | where |
|---|---|
| the hand-drawn maps | wherever the project publishes them. Only the examples below are not art here |
| the hand-drawn routes that lie over a map | `addons/remapster2/routes` |
| the maps that mapgen draws | `map.svg` and the other drawings in `zones/` |
| the map data: markers, exits, positions and shapes | everything else in `zones/` but the scripts, and `addons/remapster/metadata`. The data and text files in the folders `mapgen-artifacts` are part of it. Some positions and boxes are not ours: see "What is not ours" below |
| the markers | the PNG files in `addons/remapster2/themes/paper/paper/icons` and in `assets/markers` |
| the paper | `assets/paper` |
| the themes | `paper`, `midnight`, `blueprint`, `dark-clean` and `game`: their folders in `addons/remapster2/themes`, and the zip that is made of each |
| what players get of all this | the files of the maps, the five themes and the DLL's own copies of them, in the packages of the addon |

These parts of `assets` are not art here, but under the licence of the code, as mapgen works with them as with a script:

- the examples in `assets/examples` and `assets/style`, also where they show parts of the maps
- the stencils in `assets/stencils`
- the ornaments in `assets/ornaments`
- the torn edge in `assets/edge`

Two more things are under the licence of the code, although they lie among the art:

- the pictures of ships that are made from the stencils: `ship-airship.svg`, `ship-ferry.svg` and `ship-manaclipper.svg` in the theme `paper`
- the scripts in `zones/`, which the agents of mapgen wrote for their work: the `.py` and `.sh` files in the folders `mapgen-artifacts`

The fonts in the themes have licences of their own, which lie beside them.

## What is not ours

A community mapping effort of about ten years ago gave us two things. We thank everybody who took part. We do not claim either of them, and this licence does not cover them.

**893 positions of markers.** They are:

- in `zones/<zone>/markers.json`, the entries with `"source": "community"`
- in `addons/remapster/metadata/zones`, the positions in the world that stand in comments beside the markers. A few more stand there, which are not ours either
- in `zones/<zone>/<id>/features.geojson`, the places of many of the same markers on the map

The packages of the addon do not have them. The pictures that we make for BG-Wiki do show places of chests and coffers from it, and we do not claim those there either.

**The 1,290 boxes in `tools/gatherers/bounds.json`.** Each box says which map a part of a zone belongs to. 1,276 of them have the corners that the effort gave them, and 14 we added or changed. Some also got another map number from us. We do not claim any of them. This is where they end up:

- in `zones/<zone>/exits.generated.json`, the entries with `"map_by": "community boxes"` have the number of a map that was chosen with a box. In any entry there, a box may also have chosen the map that the exit leads to. No position comes from a box
- in `zones/9/floors.json` and `addons/remapster/metadata/zones/9.json`, three boxes are the same as three that the effort had for that zone

The packages of the addon do not have the boxes. A box may have chosen the map that an exit there leads to.

## What you may do

- Look at the art where the project publishes it on GitHub.
- Play with it in the addon, as the project publishes the addon.
- Use it as a DAT mod, if the project publishes one.
- Show the game with the map in it, in screenshots, streams and videos. You do not have to ask for that.
- Use our maps from BG-Wiki, as "Who has permission" below says.
- Put pieces of our theme `paper` into a theme of your own, and share that. It has to be a theme for Remapster, and it has to name us, for example with this line in `package.toml`: `# With pieces of the theme paper of Remapster, by Akaden and Spalose.`
- Copy our themes `midnight`, `blueprint`, `dark-clean` and `game`, change them, and share what you made as a theme of your own. That too has to be a theme for Remapster and has to name us, for example with this line in `package.toml`: `# Made from the theme midnight of Remapster, by Akaden and Spalose.` This does not go for the theme `paper`: of that one only pieces, as above.
- Put a theme that you or somebody else made from `midnight`, `blueprint`, `dark-clean` or `game` into a changed version of the addon, if the theme names us in that way and has no pieces of `paper` in it.

## What you have to ask for

Everything else. For example:

- a changed version of the addon that has any other art of ours in it: our maps, markers, paper, map data, one of our five themes as it is, or a theme with pieces of `paper`. The code allows you to publish a changed version. The art in it does not come along: put your own in, or ask.
- our maps or our map data in another addon, a tool, a website or a book.
- a changed version of a map.

For our maps on BG-Wiki the next part counts.

Contact the editors, and wait for a clear yes. If you get it, name the project where people see it: "Remapster, by Akaden and Spalose".

## Who has permission

**BG-Wiki.** The project uploads its maps there itself. What is uploaded there is under the terms of the wiki. Others may change our maps there, and the wiki may host the changed ones. The history of the file on the wiki says who made what, and that is enough there.

Whoever uses those pictures anywhere else, such as in a guide of their own, has to name the project: "Remapster, by Akaden and Spalose".

## What we do not promise

The art comes as it is. We do not promise that a map is right, and we do not answer for what happens when you use it.

This licence is about our own work only. FINAL FANTASY XI and all that belongs to it are Square Enix's. Remapster is not made or approved by Square Enix.
