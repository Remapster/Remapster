# Remapster

Remapster shows better maps in Final Fantasy XI: a Windower 4 addon by Akaden with hand-drawn maps by Spalose. This repository also holds `mapgen`, the tool that draws new maps as SVG from the game's own data.

| folder | what it is |
|---|---|
| [`addons/`](addons/) | Addons for Windower 4. `remapster/` is the map addon with its images and metadata; [`remapster_capture/`](addons/remapster_capture/README.md) records where NPCs stand. [`remapster2/`](addons/remapster2/README.md) is the next map addon, for Windower 4 and Ashita v4, in development. |
| [`assets/`](assets/README.md) | Stencils, the style's data, and example pictures. |
| [`docs/`](docs/README.md) | Texts: mapgen's spec and installation, the measurements behind the style, the rules for icons and ornaments. |
| [`tools/`](tools/) | Scripts. [`mapgen/`](tools/mapgen/README.md) makes maps, [`gatherers/`](tools/gatherers/README.md) places markers; `style/`, `icons/` and `ornaments/` hold the small ones. |
| [`zones/`](zones/README.md) | What mapgen made, one folder per zone and map: the data, the drawings and the finished `map.svg`. |
| `.claude/` | Skills and agents for Claude Code. |

At the root are `mg` (mapgen), `mgpy` (Python with its packages) and `xi` (the map viewer), each with a `.cmd` twin for Windows, and `mapgen.settings.json`, mapgen's defaults. Your own values go in `local.settings.json`, which git ignores.

## Where to start

- **Make a map:** [install it with Claude](docs/mapgen/NEW-COMPUTER.md) ([by hand](docs/mapgen/INSTALL.md)), then start Claude Code in the repository and ask for the map: "draw Rabao". It works by [the coordinator skill](.claude/skills/remapster-coordinator/SKILL.md). The commands are in [`tools/mapgen/README.md`](tools/mapgen/README.md).
- **How the maps look**: [the style guide](.claude/skills/remapster-style-guide/index.html), pages to open in a browser.
- **The terms** we use for maps, runs and roles: [the terminology skill](.claude/skills/remapster-terminology/SKILL.md).
- **Edit the labels of a map by hand:** [`docs/map-editor.md`](docs/map-editor.md). It needs neither the game nor Claude.
- **Change how maps look:** [`docs/style/README.md`](docs/style/README.md).
- **Use the addon:** below.

## Load the addon in Windower

Windower loads `addons/<name>/<name>.lua`, so it needs a folder `addons/remapster` of its own. Make that a link to this repository's `addons/remapster`; then a `git pull` updates the addon. Keep the repository itself outside Windower's `addons` folder.

Windows, in cmd, from the repository (a junction needs no administrator rights). **Not tried on Windows yet.**

```
mklink /J "C:\Windower\addons\remapster" "%CD%\addons\remapster"
```

Linux, from the repository, with your own path to Windower:

```sh
ln -s "$PWD/addons/remapster" /path/to/Windower/addons/remapster
```

Then `//lua load remapster` in the game, and `//map help`.

**If you had the addon before 2026-12-22,** when the repository itself was the addon's folder:

1. Unload the addon and move the repository out of Windower's `addons` folder, if it is there. A folder `addons\Remapster` is in the link's way: Windows does not tell upper from lower case.
2. Make the link.
3. Take your settings along by hand: copy `data/settings.xml` from the old addon folder to `addons/remapster/data/settings.xml`. git ignores the file, so a pull does not move it. Without it the addon starts with its defaults and asks you to agree again.

## Licences

Remapster is made by Akaden and Spalose.

| what | licence |
|---|---|
| the code: all scripts and programs, with the examples that mapgen works from (`assets/examples`, `assets/style`) and the stencils, ornaments and the torn edge that it draws with (`assets/stencils`, `assets/ornaments`, `assets/edge`), the pictures of ships that are made from the stencils, and the scripts of the agents in `zones/` | [Apache License 2.0](LICENSE). Whoever passes it on, changed or not, passes on [`NOTICE`](NOTICE) too, which names the project |
| the art: the maps, the markers, the paper, the five themes of the addon, and the map data in `zones/` and `addons/remapster/metadata` | [the licence of the art](ART-LICENCE.md). All rights stay with Akaden and Spalose. Screenshots, streams and videos of the game with the map in them need no permission. The themes `midnight`, `blueprint`, `dark-clean` and `game` may be the start of a theme of your own, if it names us |
| 893 positions of markers from a community mapping effort: `"source": "community"` in `zones/<zone>/markers.json`, and comments in `addons/remapster/metadata/zones` | not ours, and we do not claim them. [The licence of the art](ART-LICENCE.md) says more |
| the work of others: fonts, crates, libraries, code that says so in the file | their own. For mapgen they are in [`THIRD_PARTY.md`](tools/mapgen/THIRD_PARTY.md). The packages of `remapster2` have those of all that is built into the DLL |

Anyone may publish a changed version of the addon. It may not have our art or our map data in it unless Akaden or Spalose said yes.

Remapster is not made or approved by Square Enix. FINAL FANTASY XI is a trademark of Square Enix. Use Remapster at your own risk.
