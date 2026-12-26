# Changing how the map looks

You change the map by editing text files and pictures. Save a file, and the game shows the change within a second or two. You never need to restart the game.

## Before you start

The files are in the folder `data` of the addon, where this guide is too:

| | |
|---|---|
| Windower | `Windower/addons/remapster2/data` |
| Ashita | `Ashita/resources/remapster2/data` |

| in it | |
|---|---|
| `skins/paper/skin.toml` | the colours, sizes and words. Each line says what it is for |
| `skins/paper/icons` | the pictures: an SVG file each, and a PNG for each marker on the map |
| `skins/paper/fonts` | the fonts |
| `layouts/default.toml` | what is on the screen, and where |

Any text editor will do, also Notepad. Commands go into the game's chat. This guide writes them for Windower, with `//rmap`. On Ashita it is `/rmap`, with one stroke.

Do not change `paper` and `default` themselves: an update of the addon replaces them. Work in a copy, as in step 1.

## 1. Make a skin of your own

1. In the folder `skins`, copy the folder `paper` and call the copy `moss`. A name has at most 24 letters: only a to z, 0 to 9, `-` and `_`, and no spaces.
2. In the game, type `//rmap skin moss`.

Nothing looks different yet, because it is a copy. All further changes are in the folder `moss`.

## 2. Change a colour

1. Open `skins/moss/skin.toml`.
2. Find this line near the top. It is the colour of the arrow that is you:

   ```toml
   arrow = "#f0a63c"       # you
   ```

3. Change it to this, and save:

   ```toml
   arrow = "#2f9e5b"       # you
   ```

The arrow on the minimap turns green. A colour is `#` and six characters, as a paint program shows it.

The pictures use the same colours. If you change `ink`, every dark line in every icon changes with it.

Six colours are those of the maps and follow the zone: `paper`, `grid`, `ruler`, `on-ruler`, `bar-dark` and `bar-light`. In Dynamis they are others than in a town. If you give one of them a value of your own, it is the same in every zone. With another `paper`, the old paper of the maps ends where the map ends, and your colour lies around it. To have no old paper at all, write `paper = false` under `[maps]` in your layout, or turn off "Old paper" in the settings.

## 3. Swap an icon

1. In `skins/moss/icons`, find `gear.svg`. It is the picture of the settings in the menu.
2. Replace it with a picture of yours that has the same name. To try it, open `gear.svg` in the text editor, replace everything in it with this, and save:

   ```svg
   <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
   <circle class="fill-arrow stroke-text" stroke-width="2" cx="16" cy="16" r="11"/>
   </svg>
   ```

3. In the game, type `//rmap settings`. The picture beside "Settings" is now a green disc. Type `//rmap settings` again to close it.

For pictures of your own:

- Save them from Inkscape as "Plain SVG", from Illustrator with "Export As" and SVG. A picture or font has at most 4 MB.
- Draw on a square, such as 32 by 32 or 64 by 64.
- Turn text into paths. Blur, filters and photos do not work; colour gradients do.
- `class="fill-ink"` fills a shape with the colour `ink` of the skin, and `class="stroke-gold"` draws its line in `gold`. A picture with colours of its own works too, but then it does not change with the skin.
- If you delete a picture, the one of `paper` is used.

These belong to the widescan: `scan.svg` is on its button, `found-npc.svg` and `found-monster.svg` are whom it found, `tracked.svg` is the crosshair around the one that you track, `edge-tracked.svg` the arrow to it at the rim of the minimap, and `track.svg` is in the settings. The colours `scan` and `tracked` are the circle and the crosshair. A skin from before there was a widescan has those of `paper`.

The pins that players put on the maps are `pin-*.svg`, one for each symbol, and `pin-number-1.svg` to `pin-number-9.svg`. All of them are on the same square, with the symbol in the middle and the number at the bottom right. `fill-pin` and `stroke-pin` are the colour that the player chose, which is one of `pin-red`, `pin-green`, `pin-blue` and `pin-purple` in `[colours]`. A number has an edge in the colour of the paper (`stroke-paper`), so that it can be read on walls, signs and other pins. `pins`, below `[sizes]`, is how large they are.

### The markers on the map

The home points, shops and all other markers are PNG files, such as `homepoint-1.png` and `itemshop.png`. `markers.toml` says which marker has which picture. It is there to look things up: a change in it does nothing in the game.

Two ways to replace one:

- **A PNG with the same name.** It has at most 96 by 96 pixels and 64 KB, and can be see-through. The map draws it pixel for pixel, with its own colours, and never larger than it is. A small picture always has its own size. One with a side of more than 48 pixels is a large one: it has exactly half its size on a screen less than 1620 high, and its own on a higher one, such as 4K.

  | you want at 1080 lines | draw | at 4K it has |
  |---|---|---|
  | up to 24 pixels | just that size | the same number of pixels, so it looks half as large |
  | 25 to 48 pixels | twice that size | twice as many, so it looks the same |

- **An SVG with the same name**, such as `homepoint-1.svg`. It counts before the PNG and is drawn as large as `markers` below `[sizes]` and `icons` below `[names]` say.

The same point of your picture stands on the place as of the one before: the foot of the crystal for a home point, the middle for a shop. All other pictures have to be SVG files.

A skin from before there were such pictures still works. It has those of `paper`, and what it had for the markers, such as `crystal.svg`, is not used any more.

## 4. Move something

Players move the minimap and its buttons with the mouse: `//rmap edit`, drag, then "Done". That changes only their own game. To change where things start for everybody, edit the layout:

1. In the folder `layouts`, copy `default.toml` and call the copy `mine.toml`.
2. In the game, type `//rmap layout mine`.
3. Open `layouts/mine.toml`, and find this line below `[widgets]`:

   ```toml
   lock = 135
   ```

4. Change it to this, and save:

   ```toml
   lock = 110
   ```

The lock moves up along the right side of the minimap. The number is an angle: 0 is the top, 90 the right, 180 the bottom and 270 the left. The file says above `[widgets]` what else you can write there.

If something does not move, you have probably moved it with the mouse before, and that counts more than the file. `//rmap reset` undoes what you did in the game, also the choice of the skin and the layout. Then type `//rmap skin moss` and `//rmap layout mine` again.

### Entries of the menu

`[menu]` in the layout says what a right click offers, and in which order. A layout from before there were pins has no "Add a pin": write `"add-pin"` into the list `map`, and add the line `pin = ["edit-pin", "delete-pin"]`. The pins themselves show in every layout. To begin without them, write `"no-pins"` into a list of `[layers]`.

### The letters along the edges of the full map

You change the strips with A to O and 1 to 15 in two files:

- `ruler`, below `[full]` in the layout, says which edges have one. With `ruler = ["left", "top"]` the other two are gone, and with `ruler = []` all four.
- `[ruler]` in `skin.toml` has their width, the size of the letters and how wide those are, the bar with a dark and a light half for each cell, the thin lines, those between the cells, and how strongly your own cell and the one under the mouse are marked. With `bar = 0` the bar is gone, with `cells = 0` the lines between the cells, and with `mouse = 0` or `you = 0` that mark. The colours are `ruler`, `on-ruler`, `bar-dark` and `bar-light` in `[colours]`; your cell has the colour `arrow`.

A skin or layout from before there were such strips still works: it gets them as `paper` and `default` have them.

## 5. When something is wrong

With a mistake in a file the map stays as it was, and chat says what to do. For example, without the `#` in step 2:

> skins/moss/skin.toml, line 19: "arrow" needs a colour in quotes: # and six of 0-9 and a-f, such as arrow = "#f0a63c". Now it is "2f9e5b".

Correct that line and save. Chat then says that the file is right again.

## 6. Go back

- To the look of the addon: type `//rmap skin paper` and `//rmap layout default`. Your files stay where they are.
- To undo one change: copy that line, or that picture, again from `paper` or `default.toml`.
- To undo everything you changed with the mouse and in the settings: type `//rmap reset`. The addon keeps what you had in a file, and chat says where.

## Your pins

Your pins are in `pins.toml`, in the folder `settings` (`config/remapster2` on Ashita). All characters have the same ones. Neither an update nor `//rmap reset` changes that file. To give pins to somebody else, copy their lines into the list in the other file; that also works while the game runs. `pins before.toml` beside it is as your pins were before you first changed one since the map was loaded, in case you delete too much.

## Your own choices

What a player changes in the game is not in these files but in the folder `settings` (`config/remapster2` on Ashita), one file per character. An update leaves it alone. The line `tracking_continuity = true` in it is "Stop tracking when in sight" in the settings: tracking ends when the creature is near enough for its own dot, and that dot has a ring until it is gone. "Use for all characters" in the settings makes your choices the start for every character that has none of its own.
