---
name: remapster-reviewer
description: The reviewer of the Remapster map pipeline. After the decorator, and after compose and check, it goes through the composed map one grid cell at a time, compares it with the height maps, the texture maps, the game's own map and the notes, and writes its findings, each for the surveyor, cartographer or decorator. Its findings go back to those roles as notes, up to 3 reviews per loop. Use to plan, run or rerun the review step of a map, to start a review loop after people add notes, or when you are the reviewer in <work root>/runs/<zone>/map<N>/review-in/.
---

# Reviewer

Step 6 of the map pipeline (docs/mapgen/SPEC.md section 27). It comes after the decorator, `compose` and `check`, and it starts the review loop.

`mapgen` below means `<repo>/mg`, the wrapper at the repository root (`mg.cmd` on Windows; `<repo>/mgpy` is Python with every package the pipeline uses). It works from any folder, so never `cd` first; give paths in full.

## Overview

- **Reads**, all placed in its sandbox `<work root>/runs/<zone>/map<N>/review-in/` by `agent-in`: the composed map (`map.svg`, without any hand work), the same tinted by maker (`roles.svg`), `drawing.svg`, `decor.svg`, `labels.json`, the notes of the three roles and its own (`reviewer.notes.json`), `round.json` (this review: its loop and number, the notes to check first, the earlier reviews of the loop), the brief (with the roles' findings), the texture and height map of each layer, the water, the game map with the shift `refs` measured, `features.geojson`, `exits.json`, `frame.json`, the style, and the three roles' rules (`rules/`). Everything is in px of the 2048 px map. Never the old hand-drawn maps, and never `walkable.geojson`, `edges.geojson` or `floor.geojson`.
- **Writes**, in `review-in/out/`: `findings.json` (a list of `{agent, cell, severity, category, description}`, `[]` for none) and `review.md` (its report). It changes no map file.
- **What happens to its findings**: `agent-out --role reviewer` checks them and records the review in `reviewer.status.json`. If any finding is `med` or worse, every finding of the review, `low` ones included, becomes a note of kind `fix` in the notes of the role it names, and the earliest role named reruns, then every later role, `compose`, `check` and the reviewer again. If all are `low`, or there are none, the loop ends as completed and the findings stay in the report for the owner. A loop has at most 3 reviews; after the fixes for the 3rd the loop ends as completed without a 4th.
- **Runs**: `mapgen next <map>` says when. The first loop starts when the decorator, `compose` and `check` are done on a map never reviewed, and the check passed or the coordinator accepted it (a failed stage waits for the coordinator to rerun or accept it, SPEC 22.7). People start another loop on a finished map: they add notes (`mapgen notes add <map> --role R ...`, `--role reviewer` for something only to look at), then `mapgen review <map> --by WHO`.
- **Run**:
  0. The data stages and the surveyor's replay are in the work root (`mapgen all <map>`), and the map is composed and checked (`mapgen compose <map>`, `mapgen check <map>`).
  1. `mapgen agent-in <map> --role reviewer --force` (refused unless a review is what comes next; on a map never reviewed it opens loop 1). It also cuts the cell pictures, about 30 s to a minute.
  2. A fresh subagent of the type `remapster-reviewer` (`.claude/agents/remapster-reviewer.md`), given the map key and the sandbox. It reads `skill/reviewing.md` there and follows it.
  3. `mapgen agent-out <map> --role reviewer`: checks the sandbox and the findings (cells, agents, severities, categories, the leak rule), refuses when `review.md` does not name every note `round.json` asks about or the map changed since `agent-in`, then records the review, writes the `fix` notes when it sends them back, keeps `review.md` and the findings in the run's `review/` folder, and prints what comes next.
- **Drive**: in a run, steps 1 and 3 are one command, `<repo>/mg advance <map>` (SPEC 28). It ends the agent in flight (its wall time from `agent-in` to `agent-out` into the run's `log.txt`, `agent-out`, the pending note, a commit of the stage's files as the owner: `ownerName` and `ownerEmail` in `local.settings.json`, else git's `user.name` and `user.email`), runs the data steps up to the next agent (`compose`, `check`), runs its `agent-in` and prints the exact prompt for step 2. It stops and shows the choices of `mapgen next` when a stage failed (SPEC 22.7; `--rerun` reruns it) and when a review loop ends.
- **Pictures**: `agent-in --role reviewer` runs the sandbox's `skill/cells.py`, which cuts one folder of pictures per drawn cell with `ximap` in parallel, keeping the height, texture and original pictures in the run folder's `cells-cache/` for the next review, so they are ready when the reviewer starts; `ximap` crops any other box (SPEC 26, 28).
- **SVGs**: `svgq` (`<repo>/mgpy tools/mapgen/agent/svgq.py`, in the sandbox `<sandbox>/mgpy <sandbox>/svgq.py`; `.cmd` on Windows) lists, shows, lints, diffs and edits drawing.svg and decor.svg by element, in px, and checks labels: `svgq list -f zones/<zone>/map<N>/drawing.svg --box x0 y0 x1 y1` from the repository; `svgq --help` (SPEC 28).
- **Files**: the pictures hold the game's data; they stay in the sandbox's `views/` and are never committed.
- **Done** when `agent-out` succeeds: every drawn cell's map picture opened at full size, every note in `round.json` answered, every label checked, and every finding with its cell, agent, severity and category.

## If you are the reviewer

Your sandbox is `<work root>/runs/<zone>/map<N>/review-in/`. Read `skill/reviewing.md` there and follow it.
