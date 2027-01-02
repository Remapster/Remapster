# Making a theme for the map

A theme changes how the map and the compass look. You can

- draw your own arrow, dots, buttons, home points, frames and every other picture,
- choose the colours, and all pictures follow,
- give the maps themselves other colours, and leave out trees, rocks and mountains,
- use another font,
- put the buttons, the clock and the bars where you want them,
- make the minimap round or square, larger or smaller.

You need a program that draws, or only a text editor. You do not have to program. Save a file, and the game shows it within a second or two, without a restart. You cannot break anything: the look of the addon is always there to go back to.

## The smallest theme

This one has two small text files and changes one colour.

1. Open the folder `themes`. On Windower it is `Windower/addons/remapster/themes`, on Ashita `Ashita/config/remapster/themes`. The addon makes it when it runs for the first time.
2. In it, make a folder `moss`, and in that the file `moss/package.toml` with these lines:

   ```toml
   name = "moss"
   author = "Your name"
   version = "1.0"
   format = 1
   ```

3. Beside that file, make another folder `moss`, and in it a folder `minimap`. In there, make the file `moss/moss/minimap/theme.toml`:

   ```toml
   [colours]
   arrow = "#2f9e5b"
   ```

4. In the game, type `//rmap theme moss` into the chat. On Ashita it is `/rmap theme moss`, with one stroke. This guide writes all commands for Windower.

If the game runs while you make the files, chat may say what is still missing. That is fine.

The arrow on the minimap that is you is green now. That is a whole theme: whatever you do not write stays as the addon has it. The full map and the compass still have the look of the addon, as `moss` has nothing for them yet.

It looks like this on your computer:

```
themes
  moss                    the package: what you share
    package.toml          whose it is
    moss                  the pack: what players choose. It can have the same name
      minimap
        theme.toml        how the minimap looks
```

If you use Windows: it hides the endings of files. In a folder window, turn on "File name extensions" in the menu "View", or your `theme.toml` may really be a `theme.toml.txt`.

If you would rather draw first, make the folder and `package.toml` as in step 1 and 2 above, and then the file `moss/moss/fullmap/theme.toml` with this one line: `# What only the full map has.` Type `//rmap theme moss`, and go to "3. Draw a picture".

## The full example: paper

The look that the addon starts with is a theme like yours. It is called `paper`, and everything that a theme can change is written out in its files, each with a short comment. So whenever this guide does not say how something works, look there.

You find it beside this guide, in the folder `paper`. On Windower that is `Windower/addons/remapster/data/themes/paper`, on Ashita `Ashita/resources/remapster/data/themes/paper`.

| in `paper` | what it has |
|---|---|
| `PICTURES.md` | a list of all pictures and what each one is |
| `paper/icons` | the pictures themselves |
| `paper/theme.toml` | the colours, and what the minimap, the full map and the compass have together |
| `paper/map.toml` | the colours of the maps themselves, and what is drawn on them |
| `paper/map-dynamis.toml` and four more | the same for the maps of some zones |
| `paper/minimap/theme.toml` | the minimap: its place, its shape and its buttons |
| `paper/fullmap/theme.toml` | the full map with its window |
| `paper/compass/theme.toml` | the compass |
| `paper/fonts` | the fonts and their licences |

Copy from there what you want to change, and only that. A theme that has every file of `paper` works too, but then it does not get what a later version of the addon makes better.

Changes in that folder do nothing in the game. There is also a `paper.zip` in your folder `themes`: the one that the game uses. You can change it, and the addon will not write over it. If you want the first one back, delete it and reload the addon. If you unpack it into a folder `paper` there, that folder counts and not the zip, and an update of the addon does not change it.

## Three smaller ones: midnight, blueprint and dark-clean

These come with the addon too. Choose one in the settings, or type `//rmap theme midnight`. They change the colours of the windows and of the maps, and the maps of Dynamis, the past, Abyssea, Escha and the Walk of Echoes have a colour of their own.

Their files are in the folders `midnight`, `blueprint` and `dark-clean` beside this guide. They are good to begin with, as they have only what is different:

- `midnight` has two pictures of the sky under its maps.
- `blueprint` leaves out trees, rocks and mountains.
- `dark-clean` puts a disc under each marker, and another one in Dynamis.

What this guide says about `paper.zip` is true for `midnight.zip`, `blueprint.zip`, `dark-clean.zip` and `game.zip` as well. To make your own out of one of them, copy its folder into your folder `themes`, give both folders and the `name` in `package.toml` a new name, and go on from there. In a copy of `game`, delete the folders `game-2` to `game-8`, as they need a pack with the name `game`. Your copy then stays with the window type in its `theme.toml`. You may share what you make of these four if it names us, see [Share it](#7-share-it). Of `paper` you may share only pieces.

## Like the windows of the game: game

With `//rmap theme game` the windows, the frame of the minimap and the compass look like the game's own windows, and the maps like those of `paper`. The theme follows the window type that you have chosen in the game, under Config, Windows, Shared, also when you change it. The pattern and the frame come from your own copy of the game, which the addon only reads.

Its files are in the folder `game` beside this guide. The pack `game` is window type 1 and has what all of them have together. The packs `game-2` to `game-8` have the colours of the others. You cannot choose those: the addon takes the right one.

Your own theme can use the game's windows too. All that it needs is `window = 6` below `[game]` in its `theme.toml`, with a number from 1 to 8. It stays with that window type, whatever the player has in the game. If the game's file cannot be read, your own `panel.svg`, `menu.svg`, `tip.svg`, `pill.svg` and `compass.svg` have its place, so make them fit. Where the full map shows more than the map has, such a window goes on beside the map, and not the paper. The note at a marker is a small window of the game too.

The maps are yours, as in any other theme. With `paper-map = true` below `[game]`, what lies on them looks as in `paper`: the dots, the arrow, the ways out, the pins and the letters of the ruler. That is good for a theme without a `map.toml`, whose colours are made for dark windows.

## The words in this guide

- A **theme** is the look of one part of the addon: of the minimap, the full map or the compass.
- A **theme pack** is a folder with a name, such as `moss`, with themes that go together. Players choose it by this name, for everything or for one part.
- A **theme package** is what you share: a folder or a zip with one pack or more in it.
- Slashes stand between folders: `moss/package.toml` is the file `package.toml` in the folder `moss`.

A name of a pack or a package has at most 24 letters: only a to z, A to Z, 0 to 9, `-` and `_`, and no spaces. No pack can have the name `minimap`, `fullmap` or `compass`, and no package the name `remapster`.

## 1. For all parts

What stands in the folder `minimap` counts only there. What all parts have together goes into a file one folder further up.

1. In the folder of the pack, make the file `moss/moss/theme.toml`:

   ```toml
   [colours]
   arrow = "#2f9e5b"
   ```

2. A pack only counts for a part that it has a folder for. So beside `minimap`, make a folder `fullmap`, and in it `moss/moss/fullmap/theme.toml`. One line is enough for now:

   ```toml
   # What only the full map has.
   ```

3. Take the colour out of the minimap's own file, as it is in the other one now. That is `moss/moss/minimap/theme.toml` again:

   ```toml
   # What only the minimap has.
   ```

4. Type `//rmap theme moss` once more, as the pack has something for the full map only now.

You can also choose a theme in the settings: type `//rmap settings`. "Theme" changes everything that the pack has a theme for, "Minimap", "Full map" and "Compass" below it only that part. The eye beside the minimap and the compass shows or hides them. The compass comes in step 5.

## 2. Change colours

Write more lines below `[colours]` in `moss/moss/theme.toml`, and save:

```toml
[colours]
arrow = "#2f9e5b"
ink = "#24382a"
gold = "#a8c97f"
button = "#e6f0d8"
panel = "#1c2b21"
```

A colour is `#` and six characters, as a paint program shows it. All colours that there are, and what each is for, are in `paper/theme.toml` of our example. So are the sizes and the fonts. Copy the lines that you want to change, with the line in `[ ]` above them.

The pictures use the same colours. If you change `ink`, every dark line in every icon changes with it.

For a dark theme leave `ink` dark, also when the maps are dark: the names of pins are in `ink`, and where `name` of `map.toml` stands out more from the paper, they have that colour. Give the pictures on the buttons a light colour of their own, `on-button`, such as `button = "#22303a"` with `on-button = "#e4ecf2"`. The rim around all dots is `ring`: dark on light maps and light on dark ones is easy to see.

The dots of other players cannot be hidden: a dot that is too small or too faint to see is a mistake, and the map says so.

### The maps themselves

They have a file of their own, `map.toml`. Make `moss/moss/map.toml`:

```toml
[colours]
paper = "#dfe6cf"
floor = "#eef2dd"
ground = "#cfdcb4"
ground-edge = "#b9ca98"
wall = "#24382a"

[show]
rocks = false
```

The maps are green now, and the rocks are gone from them. What you leave out is as in `paper/map.toml` of our example, where each line says what it is for. These are all the names:

| names | what has this colour |
|---|---|
| `paper` | where there is no floor, everything beside the map, and a thin rim round trees, rocks, mountains and names |
| `floor`, `ground`, `ground-edge`, `road`, `building` | the floor of towns and dungeons, natural ground, the same near the walls, roads, and houses that nobody can walk into |
| `pit`, `snow`, `sand`, `lava` | other kinds of ground. No map has snow, sand or lava yet |
| `wall` | walls, coasts and everything that nobody can walk through |
| `stairs`, `drawing`, `trail` | the steps of stairs, the outlines of what is drawn on the ground, and dashed lines for ways under something |
| `water`, `water-edge`, `water-line`, `pond` | seas, lakes and rivers, their edges, waves, and small ponds |
| `grass`, `tree`, `palm`, `canopy`, `rock`, `mountain`, `crystal` | what grows or stands there |
| `one-way`, `one-way-edge` | the arrows where one can only go one way, and the edge around them; `one-way` also the bars where a barrier closes a way |
| `way-out`, `way-home` | the arrows at the ways to other maps and to the Residential Area, and the names there when they have no plate |
| `shadow`, `light` | the darkest and the lightest shade of the ground |
| `grid` | the lines between the cells. On a dark paper they make everything lighter, on a light one darker, so walls show through them |
| `name`, `name-water` | the names of places, and those of seas, lakes and rivers. On dark maps the names of pins have the colour `name` too |
| `ruler`, `on-ruler`, `bar-dark`, `bar-light` | the strips with letters and numbers along the edges of the full map, what is written there, and the bar in two colours beside them |
| `cone`, `cone-edge` | what the camera sees |

- Below `[show]`, `trees`, `rocks` and `mountains` can be `false`. Walls, water, stairs and arrows always show. Where a tree or a rock was, the ground may keep a little of its rim.
- Below `[shading]`, `strength = 0` takes away light and shade on the ground, and `0.5` leaves half of it.
- Water, grass and pits lie thinly over the ground, so they look lighter than you write them.
- A `map.toml` in the folder `minimap` or `fullmap` is only for that one. Two looks need a little more work from the game than one, so use one file for both if they look the same.

Some zones look different in the theme of the addon: Dynamis is brown and the past is pale. As soon as you have a `map.toml`, your maps look the same in every zone. If you want another look there too, make one or more of these files beside it, with only what is different: `map-dynamis.toml`, `map-shadowreign.toml` for the past, `map-abyssea.toml`, `map-escha.toml` and `map-woe.toml` for the Walk of Echoes. A file for some zones goes over every `map.toml`, also when it is in the base of your pack.

With one of these files and no `map.toml`, only those zones change. What the file leaves out is then as in the file of the addon with the same name.

### What lies over the maps

Our maps lie on old paper with stains and creases. It is one picture, which makes their colours lighter and darker, so in `moss` they go along with your green. You can have a picture of your own instead, or none:

1. Make the folder `moss/moss/pictures`, and put a JPEG of exactly 1024 by 1024 pixels into it, such as `bark.jpg`. It can have up to 2 MB. A package can have 24 of them.
2. Put this at the end of `moss/moss/map.toml`:

   ```toml
   [background]
   picture = "bark.jpg"
   ```

The picture covers a whole map and goes on beside it, where it is mirrored. It turns and zooms with the map.

- `picture = false` is a plain colour, and `picture = true` the old paper again.
- The map gives your picture the colour `paper`. To see it with its own colours, `paper` has to be its middle colour. If yours is another one, chat says which it has to be when you make a zip, in section 7.
- It lies over floors and walls too. There only what is lighter or darker than its middle colour shows. Take a calm one: with strong light and dark in it, the walls are hard to see.
- `map-dynamis.toml` and the others can have their own `[background]`. Without one they have that of your `map.toml`. The old paper is the one of those zones, if you have a file for them.
- The player can turn it off with "Background picture" in the settings.
- A theme goes to others with every picture in it. Take one that you made yourself or may share, and nothing out of the game.

## 3. Draw a picture

1. In the folder of the pack, make a folder `icons`.
2. Put a picture into it that has the name of the one that you want to replace. `PICTURES.md` of our example has a list of all of them. To try it, make the file `moss/moss/icons/gear.svg` with this in it:

   ```svg
   <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
   <circle class="fill-arrow stroke-text" stroke-width="2" cx="16" cy="16" r="11"/>
   </svg>
   ```

3. In the game, type `//rmap settings`. The picture beside "Settings" is now a green disc. Type `//rmap settings` again to close it.

For pictures of your own:

- Save them from Inkscape as "Plain SVG", from Illustrator with "Export As" and SVG.
- Draw on a square, such as 32 by 32 or 64 by 64. Keep everything inside it.
- Turn text into paths. Blur, filters, patterns and photos do not work. Colour gradients do.
- Keep them simple. One picture can have up to 3000 points, and all pictures of a theme together about 30,000. The largest one of the addon has 300. If one is too much for the map, chat says so.
- `class="fill-ink"` fills a shape with the colour `ink` of your theme, and `class="stroke-gold"` draws its line in `gold`. A picture with colours of its own works too, but then it does not change with the theme.
- A picture in `minimap/icons` is only for the minimap, one in `fullmap/icons` only for the full map, and one in `compass/icons` only for the compass.
- If you delete a picture, you see the one of the addon again.

Draw the pins that players put on the maps, `pin-*.svg`, and their numbers all on the same square, with the symbol in the middle and the number at the bottom right. `fill-pin` and `stroke-pin` are the colour that the player chose: `pin-red`, `pin-green`, `pin-blue` or `pin-purple` in `[colours]`.

### Ships

`ship-airship.svg`, `ship-ferry.svg` and `ship-manaclipper.svg` are the ships in the ports, seen from above. Draw them with the bow up. The map draws them in their true size, so fill the picture as ours do:

| picture | its side | the ship is long | and wide |
|---|---|---|---|
| `ship-airship.svg` | 64 yalms | 62, 67 with the propellers | 28, 39 with the propellers |
| `ship-ferry.svg` | 62 yalms | 60 | 22 |
| `ship-manaclipper.svg` | 48 yalms | 46, 60 with the bowsprit | 26, 42 with the paddles |

They are on the map, so they have its colours: besides those of `theme.toml`, these of `map.toml` work in every picture: `paper`, `building`, `floor`, `wall`, `drawing`, `one-way`, `way-out`, `way-home`, `name`, `name-water`, `grid`, `ruler`, `on-ruler`, `bar-dark`, `bar-light`, `cone` and `cone-edge`.

### Lifts

`platform.svg` is the platform of a lift from above, and `platform-round.svg` one that is a disc. The map draws them as large as the real one, so fill the picture. Most platforms are 5 to 8 yalms wide, four rooms in Pso'Xja 16. `lift-arrow.svg` lies on it while it moves. Draw it pointing up: the map turns it for the way down. Both can have the same colours as the ships.

`gate.svg` lies across a way that is closed: a gate of a castle, or a boulder. While the way is free only a short piece of it is left. `gate-unknown.svg` is there while you are too far away for the game to know. Draw both square. The map makes them as long as the real gate: the quarters at the left and right stay as they are, and it stretches the middle of `gate.svg` and repeats that of `gate-unknown.svg`. So dashes have to fit together where the middle begins and ends. A gate that is less than 6 pixels thick on a screen 1080 high has no room for edges and a colour between them, and `gate-far.svg` and `gate-unknown-far.svg` take their place: a plain line that says closed, and one with gaps. `gate.svg` stays for the piece that is left of an open one. They can have the same colours as the ships.

`gate-unknown-rooms.svg` is the mark at a door of Nyzul Isle while the map hides the rooms behind it. It works like `gate-unknown.svg`, but it is at least 26 pixels long and 9 thick on a screen 1080 high, so it is larger than the door and lies over the walls beside it. Ours has a piece of paper under the dashes, which keeps them apart from the walls. The rooms behind such a door are faint: the map shows them with 30 % of their strength on your `paper`. That needs nothing from a theme, but look at it once if your `floor` and `paper` are nearly the same.

`gas.svg` is gas that comes and goes and closes the way while it is there. The map draws it as wide as the real one, and at least 18 pixels on a screen 1080 high. Let the map shine through: some of it lies on ledges that are one yalm wide. `gas-unknown.svg` is there while you are too far away for the game to know. Below 40 pixels `gas-far.svg` and `gas-unknown-far.svg` take their place, so draw those with few and bold lines. All four can have the same colours as the ships. Make them look different from the dark clouds that are drawn on the map, which never go away.

### You, and what the camera sees

`arrow.svg` is you, on both maps. Draw it pointing up: the map turns it to where your character looks. It does not have to be an arrow. A boat, a chocobo or a round face works too, as long as one can see which way is its front.

The view cone starts at the camera or at you and shows what the camera sees. Its colours are `cone` and `cone-edge` in `map.toml`. How strong, how long and how sharp it is stands below `[cone]`, in the file of each of the two maps. To try it, put this into `moss/moss/fullmap/theme.toml`:

```toml
[cone]
strength = 0.2
length = 60
edge = 0
```

On the full map the cone is fainter now, ends after 60 yalms and has no lines along its sides. How wide it is follows the game's picture. Keep it faint: it lies over the walls. The player switches it on and off and chooses where it starts, so a theme cannot.

### The markers on the map

The home points, shops and all other markers are PNG files, such as `homepoint-1.png` and `itemshop.png`. `markers.toml` in the folder `data` of the addon says which marker has which picture. There are two ways to replace one:

- **A PNG with the same name.** It has at most 96 by 96 pixels and 64 KB, and can be see-through. The map draws it with its own colours, and pixel for pixel when the player has set "Interface size" to 100%. At another size, such as the 75% that everybody starts with, it is that much smaller or larger. What follows is for 100%. A small picture always has its own size. One with a side of more than 48 pixels is a large one: it has exactly half its size on a screen less than 1620 high, and its own on a higher one, such as 4K.

  | you want at 1080 lines | draw | at 4K it has |
  |---|---|---|
  | up to 24 pixels | just that size | the same number of pixels, so it looks half as large |
  | 25 to 48 pixels | twice that size | twice as many, so it looks the same |

- **An SVG with the same name**, such as `homepoint-1.svg`. It is drawn as large as `markers` below `[sizes]` in the minimap's `theme.toml` and `icons` below `[names]` in the full map's say.

The same point of your picture stands on the place as of the one before: the foot of the crystal for a home point, the middle for a shop. All other pictures have to be SVG files.

A `theme.toml` can change all markers together. Write `[markers]` on a line of its own, and below it what you want of these:

- `scale = 1.4` makes all of them larger, the ways out too. It goes from 0.5 to 2. With another number than 1 a PNG is no longer drawn pixel for pixel and looks a little softer.
- `plate = "coin"` puts your picture `coin.svg` from the folder `icons` under each of them, which helps on a dark or a busy map. The plain arrows of the ways out get none. It is drawn many times, so keep it simple: with more than about 500 points it is left out, and chat says so.
- `plate-size = 1.3` is how large that is, by the longer side of the marker on it. It goes from 1 to 1.5.

A name or another marker that has no room beside a large one only shows when the player zooms in, so look at a town on the full map before you share it. On the minimap a large marker goes away sooner near the edge, as it only shows whole, and zooming in does not help there.

Paint a plate in colours of its own. One that takes a colour of the map, such as `fill-paper`, has the colour of the normal zones on the minimap, also where you give the map another one, such as in Dynamis.

### Other pictures in some zones

Pictures in a folder `icons-dynamis` go over those in `icons` while the map shows Dynamis. The other names are `icons-shadowreign`, `icons-abyssea`, `icons-escha` and `icons-woe`, for the same zones as `map-shadowreign.toml` and the others in section 2. Put only those into it that are to be different. It works for every picture of the two maps, in the folder of the pack or in `minimap` and `fullmap`, and not for the compass.

A picture there goes before every other one with its name, also before one in `minimap/icons`.

### A border around the minimap

`picture = "ring"` below `[border]` in the minimap's `theme.toml` lays your `ring.svg` over the edge of the minimap. The file of the addon says how large the map is inside your picture. With `lines = []` the lines that are there now go away.

### Fonts

Put the file of the font, a `.ttf` or `.otf`, into a folder `fonts` of the pack, and write its name into `font` below `[text]`. When you share a theme, you share its fonts: use only those whose licence allows that, and put the licence beside them. Joined letters of a font, such as one shape for "fi", are not used, and a font with coloured letters does not work. A font whose letters take very long to draw is left out, and so are the last ones of a great many fonts. Chat names them.

## 4. Move things

What is on the minimap and where is in the minimap's own file. Put this into `moss/moss/minimap/theme.toml`:

```toml
[place]
size = 280

[buttons]
lock = 110
clock = { at = "bottom-left", shift = [0, 30] }
```

The minimap is a little larger, the lock moves up along its right side, and the clock shows. The number is an angle: 0 is the top, 90 the right, 180 the bottom and 270 the left. What else you can write there is in `paper/minimap/theme.toml` of our example.

The button for the full map is at the top left, the one for the settings at the top right, the lock at the bottom right, and the two for the zoom are at the right, one on the other. All but the lock were at other places in earlier versions. If your theme has something of its own at 315, 45 or 90 degrees, or in an upper corner, look whether two lie on each other now. Give one of them another place, or take it away, such as with `settings = false`.

The full map has its own file for that. Put this into `moss/moss/fullmap/theme.toml`:

```toml
[place]
strip = "right"
ruler = ["top", "left"]
```

The switches, the zoom and the buttons beside it are on the right now, and the letters and numbers of the cells only at two edges. With `header = "bottom"` the title is below the map, and its lists open upwards. These lists look like the right-click menu: `menu.svg`, `menu-row.svg` and `[menu]` in `theme.toml` are for both.

Earlier versions had the zoom and two buttons in a corner of the map, and the numbers of the maps beside it. A theme from then still works. `controls` below `[place]`, `inset`, `beside`, `bar`, `disc`, `steps` and `here` below `[window]`, and the pictures `ring`, `floor`, `minus` and `plus` do nothing any more, so you can take them out. Only keep a `ring.svg` that your theme names as `picture` below `[border]`.

What a player did in the game counts more than your theme:

- Where they moved the minimap or the compass, and how large they made it, stays with every theme.
- Where they moved a button is remembered for each theme.
- A button that they switched on or off stays that way in every theme that has a place for it.

So if something does not move in your game, you have probably moved it yourself before. `//rmap reset` undoes all that, also the choice of the theme. If you have used "Use for all characters", type `//rmap reset all`. Then type `//rmap theme moss` again.

## 5. The compass

The compass is a bar at the top of the screen, with the directions that the camera looks in and with the enemies, party members and the pet around you. It is off at the start. Type `//rmap compass` to see it.

Put this into `moss/moss/compass/theme.toml`:

```toml
[place]
width = 700

[bar]
letters = 19
tick = 10
quiet = 0.5
```

Then type `//rmap theme moss` once more, as the pack has something for the compass only now. The bar is narrower, its letters are a little smaller and its short lines longer, and it is not as faint while a menu of the game is open. Its colours are those of `moss`: the bar has `panel`, its edge `ink` and `gold`, the letters `text` and the N `arrow`.

- `[place]` says where the bar is and how large. That counts for players who have not moved or resized it.
- `[bar]` says what is on it. All numbers are for a bar as high as `height` says. When a player makes the bar higher, everything on it grows with it.
- All that you can write is in `paper/compass/theme.toml` of our example.

The pictures of the compass:

- `compass.svg` is the bar. It is stretched to its width: its left and right end keep their shape, and what is in the middle gets longer.
- `compass-notch.svg` is the mark in the middle, at the upper edge. That is where the camera looks.
- `compass-end.svg` is the small arrow at an end, when the creature that you track is farther to that side. Draw it pointing to the right.
- `dot-monster.svg`, `dot-party.svg` and `dot-pet.svg` are who is around you, and `target.svg`, `watched.svg` and `tracked.svg` the marks around them. `dot-npc.svg`, `found-npc.svg` and `found-monster.svg` are only there for one that you track. They are the same pictures as on the maps. Put one into `compass/icons` to have another one only here.

Whether the compass shows, and whether it shows who is higher up and who is closer, belongs to the player and not to a theme.

## 6. Make a variant

One package can have several packs. A second one does not have to repeat the first: with `base` it goes on from it, and has only what is different.

1. In your package, beside the folder of the first pack, make a folder `moss-square`, and in it `moss/moss-square/theme.toml`:

   ```toml
   base = "moss"
   ```

2. Make a folder `minimap` in it, and in that `moss/moss-square/minimap/theme.toml`:

   ```toml
   [place]
   shape = "square"

   [buttons]
   lock = "bottom-right"
   ```

3. In the game, type `//rmap theme moss-square`.

It has the colours, the green disc, the full map and the compass of `moss`, around a square minimap. If you change a colour in `moss`, it changes here too. `base` is always the first line of the file, above everything in `[ ]`. The pack that it names has to be in the same package, and cannot have a `base` itself.

If something is there several times, the nearest one counts: first the folder of the widget in your pack, then the pack itself, then the same two of its base, and then the theme of the addon. That is always the one inside the addon, also when you changed your `paper.zip`. Only what is for some zones goes before all of these: the pictures in folders such as `icons-dynamis`, and files such as `map-dynamis.toml`.

## 7. Share it

1. In the game, type `//rmap theme zip moss`, with the name of the package. The addon looks at everything in it, also at packs that you do not use now. If something is wrong, it says what, and makes no zip. It also names pictures that the map does not use, as their names are not right.

   It may tell you what is hard to see too, such as walls that have nearly the colour of the floor. That is only a hint. The zip is made all the same, and nobody who uses your theme hears of it.

2. The zip is in the folder `themes`, beside your package: `moss-1.0.zip`. Send that file to others.

They put it into their own folder `themes`, as it is. They do not have to unpack it or restart the game. Then they choose it in the settings, or type `//rmap theme moss`.

When you change something later, write a higher `version` into `package.toml`, such as `1.1`, and make a new zip. The addon never writes over one that is there. If somebody has both zips, the newer file counts.

**Whose pictures are they?** What you drew is yours. You may also put pieces of our theme `paper` into a theme for Remapster and share it, if you name us. This line in your `package.toml` is enough: `# With pieces of the theme paper of Remapster, by Akaden and Spalose.` You may also begin with a copy of `midnight`, `blueprint`, `dark-clean` or `game`, change it, and share that as a theme of your own for Remapster, with a line such as `# Made from the theme midnight of Remapster, by Akaden and Spalose.` Such a theme may also be part of a changed version of the addon, if it has no pieces of `paper` in it. Our pictures are not for anything else unless we say yes: `ART-LICENCE.txt` in the folder `licences` of the addon has the rules.

You can also make the zip yourself, with Windows or any other program. A package has at most 8 MB as a zip and 12 MB unpacked. A single file has at most 4 MB, a `.toml` 16 KB, and `package.toml` 4 KB. A package has at most 16 packs and 1000 files.

## 8. When something is wrong

With a mistake in a file the map stays as it was, and chat says what to do. For example, without the `#` in the colour of the arrow:

> themes/moss/moss/theme.toml, line 2: "arrow" needs a colour in quotes: # and six of 0-9 and a-f, such as arrow = "#f0a63c". Now it is "2f9e5b".

Correct that line and save. Chat then says that the file is right again.

A background picture that you delete is gone at once, and the maps are a plain colour until it is there again.

If nothing changes and chat says nothing, compare the name of your file with the one in our example, letter by letter, and look whether it is in the right folder: `icons`, not `icon`.

If the game cannot use your theme at all when it starts, you see `paper` from your folder `themes`, and if that does not work either, the one inside the addon. The reason and the name of the file are in the console of Windower, or in the newest file in the folder `logs` of Ashita.

If your theme does not show in the settings, look at the chat: it says once what is missing. `//rmap theme` lists all themes that there are.

## 9. Go back

- To the look of the addon: type `//rmap theme paper/paper`. Your files stay where they are.
- To undo one change: delete that line, or that picture.
- To undo everything you changed with the mouse and in the settings: type `//rmap reset`. What you set with "Use for all characters" goes only with `//rmap reset all`. The addon keeps what you had in a file, and chat says where.

## Other files of yours

They are in the folder `settings` beside your `themes` on Windower, and in `config/remapster` on Ashita. An update leaves them alone.

- **Your choices**, one file for each character. `on = false` below `[minimap]` and `on = true` below `[compass]` are the switches of the two. "Use for all characters" in the settings makes them the start for every character that has none of its own. `hide-compass = true` below `[game]` hides the game's own compass, with its clock and position. The line `tracking_continuity = true` is "Stop tracking when in sight": tracking ends when the creature is near enough for its own dot, and that dot has a ring until it is gone.
- **Your pins**, in `pins.toml`, the same ones for all characters. `//rmap reset` does not change that file either. To give pins to somebody else, copy their lines into the list in the other file; that also works while the game runs. `pins before.toml` is as your pins were before you first changed one since the map was loaded, in case you delete too much.
- **Your words**, in `my-words.toml`, if you want other ones or another language. Make that file, and copy the lines that you want to change from `words.toml` in the folder `data`.

Skins and layouts from earlier test versions do not work any more. They are themes now. To take one over, make a pack as at the beginning and copy your colours and pictures into it. If you go back to version 0.2.0 of the addon, it calls the new lines in your settings mistakes and uses the rest.
