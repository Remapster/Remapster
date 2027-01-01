# Remapster

Remapster puts better maps into FINAL FANTASY XI. It is an addon for Windower 4 and Ashita v4 with a full map, a minimap and a compass, by Akaden and Spalose, and it is in beta.

**You want to play with it?** Get it from [Remapster/downloads](https://github.com/Remapster/downloads), which also says how to install it. Something does not work, or a map is wrong? [Report it there](https://github.com/Remapster/downloads/issues).

This repository has the source: the addon, the maps, and `mapgen`, the tool that draws them as SVG from the game's own data. Claude does the drawing, by the rules and the feedback of Akaden and Spalose.

| folder | what it is |
|---|---|
| [`addons/`](addons/) | [`remapster/`](addons/remapster/README.md) is the addon. The first Remapster, an addon with hand-drawn maps by Spalose, is not in this repository, neither its code nor its pictures. What mapgen reads of its data is in `zones/<zone>/first-addon.json`. |
| [`assets/`](assets/README.md) | Stencils, the style's data, and example pictures. |
| [`docs/`](docs/README.md) | Texts: mapgen's spec and installation, the measurements behind the style, the rules for icons and ornaments. |
| [`tools/`](tools/) | Scripts. [`mapgen/`](tools/mapgen/README.md) makes maps, [`gatherers/`](tools/gatherers/README.md) places markers, [`mapdat/`](tools/mapdat/README.md) puts a PNG into a map file of the game; `style/`, `icons/` and `ornaments/` hold the small ones. |
| [`zones/`](zones/README.md) | What mapgen made, one folder per zone and map: the data, the drawings and the finished `map.svg`. |
| `.claude/` | Skills and agents for Claude Code. |

At the root are `mg` (mapgen), `mgpy` (Python with its packages) and `xi` (the map viewer), each with a `.cmd` twin for Windows, and `mapgen.settings.json`, mapgen's defaults. Your own values go in `local.settings.json`, which git ignores.

## Get the source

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

## Where to start

- **Make a map:** [install it with Claude](docs/mapgen/NEW-COMPUTER.md) ([by hand](docs/mapgen/INSTALL.md)), then start Claude Code in the repository and ask for the map: "draw Rabao". It works by [the coordinator skill](.claude/skills/remapster-coordinator/SKILL.md). The commands are in [`tools/mapgen/README.md`](tools/mapgen/README.md).
- **How the maps look**: [the style guide](.claude/skills/remapster-style-guide/index.html), pages to open in a browser.
- **The terms** we use for maps, runs and roles: [the terminology skill](.claude/skills/remapster-terminology/SKILL.md).
- **Edit the labels of a map by hand:** [`docs/map-editor.md`](docs/map-editor.md). It needs neither the game nor Claude.
- **Change how maps look:** [`docs/style/README.md`](docs/style/README.md).
- **Change the addon:** [`addons/remapster/README.md`](addons/remapster/README.md).

## Licences

Remapster is made by Akaden and Spalose.

| what | licence |
|---|---|
| the code: all scripts and programs, with the examples that mapgen works from (`assets/examples`, `assets/style`) and the stencils, ornaments and the torn edge that it draws with (`assets/stencils`, `assets/ornaments`, `assets/edge`), the pictures of ships that are made from the stencils, and the scripts of the agents in `zones/` | [Apache License 2.0](LICENSE). Whoever passes it on, changed or not, passes on [`NOTICE`](NOTICE) too, which names the project |
| the art: the maps, also the hand-drawn ones wherever the project publishes them (but not the examples above), the markers, the paper, the five themes of the addon, and the map data in `zones/` and `tools/gatherers/bounds.json` | [the licence of the art](ART-LICENCE.md). All rights stay with Akaden and Spalose. Screenshots, streams and videos of the game with the map in them need no permission. The themes `midnight`, `blueprint`, `dark-clean` and `game` may be the start of a theme of your own, if it names us |
| the work of others: fonts, crates, libraries, code that says so in the file | their own. For mapgen they are in [`THIRD_PARTY.md`](tools/mapgen/THIRD_PARTY.md). The packages of the addon have those of all that is built into the DLL |

Anyone may publish a changed version of the addon. It may not have our art or our map data in it unless Akaden or Spalose said yes. Only a theme that somebody made from `midnight`, `blueprint`, `dark-clean` or `game` needs no yes there, if it names us and has no pieces of `paper` in it.

How to send a change is in [`CONTRIBUTING.md`](CONTRIBUTING.md).

Remapster is not made or approved by Square Enix. FINAL FANTASY XI is a trademark of Square Enix. Use Remapster at your own risk.
