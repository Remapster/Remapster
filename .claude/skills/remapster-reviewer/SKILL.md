---
name: remapster-reviewer
description: The reviewer of Remapster maps (draft, on trial, not yet a pipeline step). It goes through a composed map one grid cell at a time, compares it with the height maps, the texture maps and the game's own map, and replies with one table of issues, each assigned to the surveyor, cartographer or decorator. Use to cut a map's review images or to review a composed map, or when you are the reviewer of a map's cells folder.
---

# Reviewer

Draft. The owner is trying this role out after the decorator. It is not in the pipeline's design yet: it has no sandbox, no `agent-in` or `agent-out`, and no notes or status file.

`cells` below means `uv run -q --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python .claude/skills/remapster-reviewer/cells.py`, run from the repository root. Type it out in full; it works the same in bash, zsh, PowerShell and cmd.

## Overview

- **Reads**: the cell folders that `cells` writes, the map's scale, notes and findings (`frame.json`, `<role>.notes.json` and `<role>.status.json` in `zones/<zone>/map<N>/`), and the rules of the three roles it reviews.
- **Writes** nothing. Its reply is one table of issues.
- **Run**:
  0. The map is composed (`zones/<zone>/map<N>/map.svg`, from the present `drawing.svg`, `decor.svg` and `labels.json`, or `cells` refuses it), and the map's cache folder in the work root holds the data stages' output and the replay of `trim.json` (`mapgen all <map>`, `mapgen extract build <map>`; see `tools/mapgen/README.md`).
  1. `cells <map> <name>` writes `<work root>/runs/<zone>/map<N>/review/<name>/cells/<cell>/`, one folder per grid cell in which the cartographer drew something. Each folder holds eight images, described in `reviewing.md`. Zone 230's 61 cells take about a minute and 100 MB. `--cells H-9 I-9` writes only those cells; `--force` replaces the cells of an earlier run with the same name.
  2. The owner looks at the images and approves them.
  3. A fresh agent gets the map key and the path of the `cells/` folder, reads `reviewing.md` and follows it.
- **Files**: the images hold Square Enix data. They stay in the work root and are never committed.
- **Done** when the reply accounts for every cell folder, in the table or in the list of cells with no issues, and says that every cell's grid image was opened at full size.

## If you are the reviewer

Read `reviewing.md`, beside this file, and follow it.
