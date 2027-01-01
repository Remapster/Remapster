# Remapster

New maps for FINAL FANTASY XI, by Akaden and Spalose. The addon puts a full map, a minimap and a compass into the game. It runs on Windower 4 and on Ashita v4.

**This is a beta.** Expect mistakes, and please [tell us](#something-is-wrong) when you find one.

The source of the addon, the maps and the tool that draws them is here too: see [The source](#the-source) below.

## Download

The newest version is under [Releases](https://github.com/Remapster/Remapster/releases). For the addon take one file:

| you play with | file |
|---|---|
| Windower 4 | the zip that ends in `-windower.zip` |
| Ashita v4 | the zip that ends in `-ashita.zip` |

You need Windows 10 or later.

The other files are our maps without the addon, which does not need them:

| file | what it is |
|---|---|
| `remapster-maps-dat-….zip` | the maps for the game's own map window, 1 GB. See [how to install it](docs/dat-pack-install.md) |
| `remapster-maps-png-….zip` | the maps as pictures of 2048 px. They are in four zips by regions of the game, 1 to 1.5 GB each. Take the regions you want |
| `remapster-maps-svg-….zip` | the maps as drawings that stay sharp at any size, on a plain ground, 62 MB. Open them in a browser or in Inkscape |

A `README.txt` in each zip says more.

## Install

**Windower 4**

1. Close the game.
2. If you have the first Remapster, delete its folder `addons\Remapster`. The new one has the same name.
3. Unpack the zip into your Windower folder, the one with `Windower.exe` in it.
4. Start the game, log in and type `//lua load remapster`

To load it at each start, add the line `lua load remapster` at the end of `scripts\init.txt`. The line of the first Remapster fits this one too.

**Ashita v4**

1. Close the game.
2. Unpack the zip into your Ashita folder, the one with `Ashita-cli.exe` in it.
3. Start the game and log in.
4. Type `/load remapster`

To load it at each start, add the line `/load remapster` at the end of `scripts\default.txt`.

The minimap appears at the top right.

## First steps

- **Alt+M** opens and closes the full map. Drag it, and zoom with the wheel.
- Click on the name of an exit to see the map behind it. "Locate me", the target at the left, brings you back.
- Right click on the map to add a pin or open the settings.
- The buttons of the minimap: at the top left the full map, at the top right the settings, plus and minus at the right to zoom. Elsewhere the minimap lets your clicks through to the game. The lock at the bottom right changes that.
- The settings have four tabs: General, Full map, Minimap and Compass. In "General" the eyes beside Minimap and Compass turn them on and off.
- `//rmap edit` lets you move and resize the minimap.
- The button beside the pin makes the full map a window. Pull its title to move it, and an edge or a corner to resize it. The same button maximizes it again.
- Everything too large or too small? Change "Interface size" in the settings, or type `//rmap size 80`.

On Ashita all commands begin with one slash: `/rmap edit`.

| command | what it does |
|---|---|
| `//rmap` | lists all commands |
| `//rmap settings` | opens the settings |
| `//rmap edit` | move and resize with the mouse, then press "Done" |
| `//rmap size 80` | the size of everything that the addon draws, from 50 to 150 percent |
| `//rmap window` | the full map as a window, or maximized. `//rmap window reset` puts the window back in the middle |
| `//rmap hide`, `//rmap show` | turns the map off and on |
| `//rmap rotate` | what is up on the minimap: north, where you face, or where the camera looks |
| `//rmap compass` | shows the compass or not |
| `//rmap theme` | lists the themes |
| `//rmap reset` | undoes all your changes. Your pins stay |
| `//rmap version` | the version, for a report |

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

- We tested it mostly on a private server, with the game under Wine on Linux. On Windows with the retail server we tried an earlier test version by hand, on both launchers.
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

Remapster is made by Akaden and Spalose. Spalose drew nearly all the markers and the old paper by hand, and the new maps follow Spalose's own. We thank everybody who gathered data for the first Remapster.

All rights to the maps, markers, paper, themes and map data stay with Akaden and Spalose. You may use them with this addon and in our map packs, and show them in screenshots, streams and videos of the game. The code of the addon is under the Apache License 2.0, and its source is [below](#the-source). The addon is built with the work of many others. All licences are in the zip, in the folder `licences`.

Not made or approved by Square Enix. FINAL FANTASY XI is a trademark of Square Enix. Use it at your own risk.

## The source

This repository has the addon, the maps, and `mapgen`, the tool that draws them as SVG from the game's own data. Claude does the drawing, by the rules and the feedback of Akaden and Spalose.

| folder | what it is |
|---|---|
| [`addons/`](addons/) | [`remapster/`](addons/remapster/README.md) is the addon. The first Remapster, an addon with hand-drawn maps by Spalose, is not in this repository, neither its code nor its pictures. What mapgen reads of its data is in `zones/<zone>/first-addon.json`. |
| [`assets/`](assets/README.md) | Stencils, the style's data, and example pictures. |
| [`docs/`](docs/README.md) | Texts: mapgen's spec and installation, the measurements behind the style, the rules for icons and ornaments. |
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
| the code: all scripts and programs, with the examples that mapgen works from (`assets/examples`, `assets/style`) and the stencils, ornaments and the torn edge that it draws with (`assets/stencils`, `assets/ornaments`, `assets/edge`), the pictures of ships that are made from the stencils, and the scripts of the agents in `zones/` | [Apache License 2.0](LICENSE). Whoever passes it on, changed or not, passes on [`NOTICE`](NOTICE) too, which names the project |
| the art: the maps, also the hand-drawn ones wherever the project publishes them (but not the examples above), the markers, the paper, the five themes of the addon, and the map data in `zones/` and `tools/gatherers/bounds.json` | [the licence of the art](ART-LICENCE.md). All rights stay with Akaden and Spalose. Screenshots, streams and videos of the game with the map in them need no permission. The themes `midnight`, `blueprint`, `dark-clean` and `game` may be the start of a theme of your own, if it names us |
| the work of others: fonts, crates, libraries, code that says so in the file | their own. For mapgen they are in [`THIRD_PARTY.md`](tools/mapgen/THIRD_PARTY.md). The packages of the addon have those of all that is built into the DLL |

Anyone may publish a changed version of the addon. It may not have our art or our map data in it unless Akaden or Spalose said yes. Only a theme that somebody made from `midnight`, `blueprint`, `dark-clean` or `game` needs no yes there, if it names us and has no pieces of `paper` in it.

How to send a change is in [`CONTRIBUTING.md`](CONTRIBUTING.md).
