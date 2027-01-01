# Remapster

New maps for FINAL FANTASY XI, by Akaden and Spalose. The Remapster addon puts a full map, a minimap and a compass into the game. It runs on Windower 4 and on Ashita v4.

**[Download](#download)** · [Install](#install) · [First steps](#first-steps) · [Something is wrong](#something-is-wrong) · [The source](#the-source)

<img src="docs/pictures/addon-in-game.webp" alt="A character in Southern San d'Oria, with the full map open as a window at the right side of the screen">

**This is a beta.** Expect mistakes, and please [tell us](#something-is-wrong) when you find one.

## The addon

### Full map

Press **Alt+M**. The map of the place where you are opens, and it stays sharp when you zoom in. Click on an exit to see the map behind it, or choose any other zone from the title.

<img src="docs/pictures/full-map.webp" alt="The full map of West Sarutabaruta with six pins, such as Camp, Bees and Meet here">

- Home points, survival guides, waypoints, shops, guilds and more have their markers. Each group has a switch.
- NPCs, monsters, your party and your pet are dots. Other players are off until you turn them on. You see only those whom the game itself shows near you.
- Add pins of your own, with a symbol, a colour, a number and a name.
- The radar button does a real Wide Scan and shows the results on the map. Click on one to track it.
- Airships and ferries are on the map while they are at the dock. Lifts, gates and the drawbridge of Port Bastok move as they do in the game, and the gas of Attohwa Chasm comes and goes.
- Attohwa Chasm and map 4 of Castle Oztroja have notes that Spalose drew by hand. The switch "Route" shows them.

<p align="center">
<img src="docs/pictures/wide-scan.webp" width="49%" alt="The results of a Wide Scan as dots inside a circle on the map of West Sarutabaruta">
<img src="docs/pictures/airship.webp" width="49%" alt="Two docks of Port Jeuno on the map. The airship to Kazham is in its dock, the dock of San d'Oria is empty">
</p>

### Minimap

It shows the same map, markers and dots in the corner of your screen. You choose what is up: north, where you face, or where the camera looks. It can be round or square, and you choose its buttons. The clock, the day, the moon and the weather are there too if you want them.

<p align="center">
<img src="docs/pictures/minimap-round.webp" width="49%" alt="The round minimap as it is at the start, with its buttons around the edge and the position below">
<img src="docs/pictures/minimap-square.webp" width="49%" alt="The square minimap with everything turned on: clock, day, moon, weather and all buttons">
</p>

### Compass

A bar at the top of the screen shows where your camera looks. Monsters, your party and your pet are on it, larger when they are closer. It is off at the start, and you turn it on in the settings.

<img src="docs/pictures/compass.webp" alt="The compass at the top of the screen in West Sarutabaruta, with dots for monsters, a party member and a pet">

### Themes

Five themes come with the addon, and you can use another one for each widget. `paper` is the one at the start. `midnight` has stars under the map, `blueprint` is white on blue without trees and rocks, and `dark-clean` is plain and dark. `game` looks like the game's own windows and follows the window type that you chose there.

<p align="center">
<img src="docs/pictures/theme-paper.webp" width="32%" alt="The full map in the theme paper, brown lines on old paper">
<img src="docs/pictures/theme-midnight.webp" width="32%" alt="The same map in the theme midnight, light lines on a dark blue sky with stars">
<img src="docs/pictures/theme-blueprint.webp" width="32%" alt="The same map in the theme blueprint, white lines on blue">
<img src="docs/pictures/theme-dark-clean.webp" width="32%" alt="The same map in the theme dark-clean, light lines on dark grey">
<img src="docs/pictures/theme-game.webp" width="32%" alt="Compass and minimap in the theme game, beside a blue window of the game itself">
<img src="docs/pictures/settings.webp" width="32%" alt="The settings with another theme for each widget, and the minimap in midnight">
</p>

A theme that somebody shares is a zip. Put it into `addons\remapster\themes` on Windower or `config\remapster\themes` on Ashita, without unpacking it, and choose it in the settings. [The guide](addons/remapster/themes/GUIDE.md) says how to make your own.

### Your own layout

Type `//rmap edit`, on Ashita `/rmap edit`, and drag the minimap and the compass where you want them. Pull a corner to resize them.

<p align="center">
<img src="docs/pictures/edit-mode.webp" width="70%" alt="The edit mode, with frames around the compass and the minimap and the buttons Done and Undo">
</p>

## The maps

There are 791 maps for 285 zones. All are new, in the style of the maps that Spalose drew by hand before. They show the walls and the ground, drops that go only one way, stairs, water, landmarks, and where each exit leads. The zones of the past, Dynamis, Abyssea and Escha have colours of their own.

<p align="center">
<img src="docs/pictures/map-bastok-markets.webp" width="32%" alt="The map of Bastok Markets">
<img src="docs/pictures/map-wajaom-woodlands.webp" width="32%" alt="The map of Wajaom Woodlands, with trees, mountains and the sea">
<img src="docs/pictures/map-halvung.webp" width="32%" alt="Map 1 of Halvung, with tunnels and lava">
<img src="docs/pictures/map-jugner-forest-s.webp" width="32%" alt="The map of Jugner Forest in the past, on pale paper">
<img src="docs/pictures/map-dynamis-san-doria.webp" width="32%" alt="The map of Dynamis - San d'Oria, on dark brown paper">
<img src="docs/pictures/map-abyssea-konschtat.webp" width="32%" alt="The map of Abyssea - Konschtat, on red paper">
</p>

Claude, an AI, draws them from the game's own data, by the rules and the feedback of Akaden and Spalose. [How the maps are made](#how-the-maps-are-made) says more.

You do not need the addon to use them. There are also packs for the game's own map window and as pictures, see below.

## Download

Open [Releases](https://github.com/Remapster/Remapster/releases). The newest version is at the top. Under "Assets" click on the file that you need. "Source code" is not the addon.

**The addon**, with all maps in it, about 50 MB. You need Windows 10 or later.

| you play with | file |
|---|---|
| Windower 4 | the zip that ends in `-windower.zip` |
| Ashita v4 | the zip that ends in `-ashita.zip` |

**Only the maps**, if you do not want the addon:

| you want them | file |
|---|---|
| in the game's own map window | `remapster-maps-dat-….zip`, 1 GB. See [how to install it](docs/dat-pack-install.md) |
| as pictures of 2048 px | `remapster-maps-png-….zip`. They are in four zips by regions of the game, 1 to 1.5 GB each. Take the regions you want |
| as drawings that stay sharp at any size | `remapster-maps-svg-….zip`, 62 MB, on a plain ground. Open them in a browser or in Inkscape |

A text file in each zip says more.

## Install

**Windower 4**

1. Close the game.
2. Unpack the zip into your Windower folder, the one with `Windower.exe` in it.
3. Start the game, log in and type `//lua load remapster`

To load it at each start, add the line `lua load remapster` at the end of `scripts\init.txt`.

**Ashita v4**

1. Close the game.
2. Unpack the zip into your Ashita folder, the one with `Ashita-cli.exe` in it.
3. Start the game, log in and type `/load remapster`

To load it at each start, add the line `/load remapster` at the end of `scripts\default.txt`.

The minimap appears at the top right. If it does not, see [Something is wrong](#something-is-wrong).

## First steps

- **Alt+M** opens and closes the full map. Drag it, and zoom with the wheel.
- Click on the name of an exit to see the map behind it. "Locate me", the target at the left, brings you back.
- Right click on the map to add a pin or open the settings.
- The buttons of the minimap: at the top left the full map, at the top right the settings, plus and minus at the right to zoom. Elsewhere the minimap lets your clicks through to the game. The lock at the bottom right changes that.
- The settings have four tabs: General, Full map, Minimap and Compass. In "General" the eyes beside Minimap and Compass turn them on and off.
- The button beside the pin makes the full map a window. Pull its title to move it, and an edge or a corner to resize it. The same button maximizes it again.
- Everything too large or too small? Change "Interface size" in the settings, or type `//rmap size 80`. It is 75 percent at the start.

<details>
<summary><b>Commands</b></summary>

On Ashita all commands begin with one slash, such as `/rmap edit`. There `/rmap` alone is also the game's command for the region map. While the addon is loaded, it lists our commands.

| command | what it does |
|---|---|
| `//rmap` | lists the commands |
| `//rmap settings` | opens the settings |
| `//rmap edit` | move and resize with the mouse, then press "Done" |
| `//rmap size 80` | how large buttons, texts, minimap and compass are, from 50 to 150 percent. A small screen does not go down to 50, as you could not read it |
| `//rmap window` | the full map as a window, or maximized. `//rmap window reset` puts the window back in the middle |
| `//rmap hide`, `//rmap show` | turns the map off and on |
| `//rmap rotate` | what is up on the minimap: north, where you face, or where the camera looks |
| `//rmap compass` | shows the compass or not |
| `//rmap theme` | lists the themes |
| `//rmap reset` | undoes your changes. `//rmap reset all` also undoes what you set for all characters. Your pins stay |
| `//rmap version` | the version, for a report |

[All commands and keys](addons/remapster/README.md#keys-commands-and-gamepad) are in the addon's README.

</details>

The text `remapster-install.txt` in the zip has more.

## Update

1. Close the game. This matters: a new version only works after a restart of the game.
2. Unpack the new zip over the old one and replace all files.
3. Start the game.

Your settings, pins and themes stay.

## Remove

Close the game and delete these. Your settings, pins and themes go with them.

- Windower: the folder `addons\remapster`
- Ashita: the file `plugins\remapster.dll` and the folders `resources\remapster` and `config\remapster`

Take the line out of your script if you added one.

## Known limits

- We tested it mostly on a private server, with the game under Wine on Linux. On Windows with the retail server we tried a test package of this version by hand, on both launchers.
- After an update of the game some parts may be missing until we have a new version, such as the dots of other characters. The chat says so.
- The circle of a Wide Scan is not exact. All jobs get 150 yalms, and Ranger and Beastmaster more from higher levels. It grows if the scan finds somebody farther away.
- On a 4K screen the home points and some other small markers are too small.
- Windower tells addons nothing about gamepads. There the full map opens with a key, the mouse or a command.
- The name of a pin cannot have Japanese letters.

## What it does in the game

It reads the game's memory to know where you and the characters near you are, and draws over the picture. It sends something to the server only for the game's own Wide Scan: scan, track and stop, when you click. If you turn on "Stop tracking when in sight", it also sends the stop by itself. If you hide the game's compass, it changes one number in the game's memory, the place of that compass. Both are off at the start.

## Something is wrong

If the map is in your way, `//lua unload remapster` or `/unload remapster` takes it off the screen.

Then please open an [issue](https://github.com/Remapster/Remapster/issues) with:

- what you did, and what happened. A screenshot helps, but look at it first: your chat can be in it
- what the chat says after `//rmap version`
- the file `error.log`, if there is one, in `addons\remapster\settings` or `config\remapster`. It has no names of characters and no chat in it

There is a form for a wrong map and one for the addon. You want to mend something yourself? [CONTRIBUTING](CONTRIBUTING.md) says how.

## Credits and licences

Remapster is made by Akaden and Spalose. Spalose drew nearly all the markers and the old paper by hand, and the new maps follow Spalose's own. We thank everybody who took part in the community mapping effort, which gathered some of the map data.

All rights to the maps, markers, paper, themes and map data stay with Akaden and Spalose. You may use them with this addon and in our map packs, and show them in screenshots, streams and videos of the game. The code of the addon is under the Apache License 2.0, and its source is [below](#the-source). The addon is built with the work of many others. All licences are in the zip, in the folder `licences`.

Not made or approved by Square Enix. FINAL FANTASY XI is a trademark of Square Enix. Use it at your own risk.

## The source

The rest of this page is for people who want to look inside, build the addon or work on the maps.

This repository has the addon, the maps, and `mapgen`, the tool that draws them as SVG from the game's own data. Claude does the drawing, by the rules and the feedback of Akaden and Spalose.

### How the maps are made

1. mapgen reads the 3D shapes of a zone from an installed game, and works out where players can walk.
2. Claude works on the map in separate roles. The surveyor cuts away the roofs that hide the floor. The cartographer draws the walls and the floor. The decorator adds water, trees, landmarks and names.
3. mapgen puts the map together, with the shading, the grid, the title, the compass and Spalose's paper.
4. The reviewer compares the finished map with the game's data and the game's own map. What is wrong goes back to the role that drew it.
5. Akaden and Spalose look at the maps and write down what has to change. That counts for every later drawing of the map too.

### What is where

| folder | what it is |
|---|---|
| [`addons/`](addons/) | [`remapster/`](addons/remapster/README.md) is the addon. An older addon with hand-drawn maps by Spalose came before it. It is not in this repository, neither its code nor its pictures. What mapgen reads of its data is in `zones/<zone>/first-addon.json`. |
| [`assets/`](assets/README.md) | Stencils, the style's data, and example pictures. |
| [`docs/`](docs/README.md) | Texts: mapgen's spec and installation, the measurements behind the style, the rules for icons and ornaments. Also the pictures of this page. |
| [`tools/`](tools/) | Scripts. [`mapgen/`](tools/mapgen/README.md) makes maps, [`gatherers/`](tools/gatherers/README.md) places markers, [`mapdat/`](tools/mapdat/README.md) puts a PNG into a map file of the game; `style/`, `icons/` and `ornaments/` hold the small ones. |
| [`zones/`](zones/README.md) | What mapgen made, one folder per zone and map: the data, the drawings and the finished `map.svg`. |
| `.claude/` | Skills and agents for Claude Code. |

At the root are `mg` (mapgen), `mgpy` (Python with its packages) and `xi` (the map viewer), each with a `.cmd` twin for Windows, and `mapgen.settings.json`, mapgen's defaults. Your own values go in `local.settings.json`, which git ignores.

### Get the source

```sh
git clone --filter=blob:none https://github.com/Remapster/Remapster.git
```

That downloads about 600 MB and takes 2 GB on the disk. Without `--filter=blob:none` git also gets every old version of every map, 2.7 GB.

**Build and test the addon.** With [Rust](https://rustup.rs) alone, on Linux or Windows, this runs its tests:

```sh
cd addons/remapster
cargo test --locked --workspace
```

What the DLL and the packages for players need is in [the addon's README](addons/remapster/README.md#build-and-install).

### Where to start

- **Make a map:** [install it with Claude](docs/mapgen/NEW-COMPUTER.md) ([by hand](docs/mapgen/INSTALL.md)), then start Claude Code in the repository and ask for the map: "draw Rabao". It works by [the coordinator skill](.claude/skills/remapster-coordinator/SKILL.md). The commands are in [`tools/mapgen/README.md`](tools/mapgen/README.md).
- **How the maps look**: [the style guide](.claude/skills/remapster-style-guide/index.html), pages to open in a browser.
- **The terms** we use for maps, runs and roles: [the terminology skill](.claude/skills/remapster-terminology/SKILL.md).
- **Edit the labels of a map by hand:** [`docs/map-editor.md`](docs/map-editor.md). It needs neither the game nor Claude.
- **Change how maps look:** [`docs/style/README.md`](docs/style/README.md).
- **Change the addon:** [`addons/remapster/README.md`](addons/remapster/README.md).

### Licences of the source

| what | licence |
|---|---|
| the code: all scripts and programs, with the examples that show people the style (`assets/examples`), those that mapgen works from (`assets/style`) and the stencils, ornaments and the torn edge that it draws with (`assets/stencils`, `assets/ornaments`, `assets/edge`), the pictures of ships that are made from the stencils, and the scripts of the agents in `zones/` | [Apache License 2.0](LICENSE). Whoever passes it on, changed or not, passes on [`NOTICE`](NOTICE) too, which names the project |
| the art: the maps, also the hand-drawn ones wherever the project publishes them (but not the examples above), the markers, the paper, the five themes of the addon, and the map data in `zones/` and `tools/gatherers/bounds.json` | [the licence of the art](ART-LICENCE.md). All rights stay with Akaden and Spalose. Screenshots, streams and videos of the game with the map in them need no permission. The themes `midnight`, `blueprint`, `dark-clean` and `game` may be the start of a theme of your own, if it names us |
| the work of others: fonts, crates, libraries, code that says so in the file | their own. For mapgen they are in [`THIRD_PARTY.md`](tools/mapgen/THIRD_PARTY.md). The packages of the addon have those of all that is built into the DLL |

Anyone may publish a changed version of the addon. It may not have our art or our map data in it unless Akaden or Spalose said yes. Only a theme that somebody made from `midnight`, `blueprint`, `dark-clean` or `game` needs no yes there, if it names us and has no pieces of `paper` in it.

How to send a change is in [`CONTRIBUTING.md`](CONTRIBUTING.md).
