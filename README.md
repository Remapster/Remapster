# Remapster

Remapster shows better maps in Final Fantasy XI: an addon by Akaden, first with hand-drawn maps by Spalose. This repository holds `mapgen`, the tool that draws new maps as SVG from the game's own data, those maps, and the next addon, which shows them.

| folder | what it is |
|---|---|
| [`addons/`](addons/) | Addons for Windower 4. [`remapster_capture/`](addons/remapster_capture/README.md) records where NPCs stand. [`remapster2/`](addons/remapster2/README.md) is the next map addon, for Windower 4 and Ashita v4, in development. `remapster/` is only what mapgen reads of the first addon, `metadata/zones`: its code and its pictures, the hand-drawn maps among them, are not in this repository. |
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
- **Build or change the next addon:** [`addons/remapster2/README.md`](addons/remapster2/README.md).
