---
name: remapster-terminology
description: The official terms of Remapster and mapgen, what each one means exactly, and the words it replaces. Use before you write or say anything about maps, runs, roles, feedback, trims, layers or links in this repository, and when an editor uses a word that has two meanings.
---

# Terminology

One word for one thing. Akaden approved these terms on 2026-12-22; Spalose has not seen them yet.

## How to use them

- Use only these terms: in answers, files, commit messages, pull requests, and in what mapgen prints.
- When an editor uses another word:
  - The meaning is clear: go on, and use the real term in your answer.
  - The word is wrong and could mislead: correct it gently, in half a sentence ("the street trim, that is").
  - The meaning is not clear: ask which term is meant, before you do anything. "Layer", "cut", "notes", "round", "place" and "setup" are the usual ones.
- Never change the words of an editor's remark. Quote it as it was written.
- Old texts keep their old words: dated entries, closed pull requests, old runs. The game's own words in its data (`sub_area`) stay too.

A session in its sandbox gets the short form, [`roles.md`](roles.md), placed as `terms.md`. When a term changes here, change it there.

## Where a decision is made

| term | what it means | replaces |
|---|---|---|
| **style guide** | how every map must look. Decided by the editors | rules, criteria, conventions |
| **feedback** | everything the editors want on one map, in every later run. One list per role: `<role>.feedback.json` | notes, wishes |
| **remark** | one item of the feedback | a note |
| **finding** | one thing the reviewer or zone reviewer wants changed or checked, until it is settled: `findings.json` | - |
| **severity** | of a finding or an issue: critical, high, medium or low | med |
| **handoff** | what one role tells the other roles about a map: `handoff.json` | notes between roles |
| **report** | what a role writes for people after its work: `reports/<role>.md` | the role's notes |
| **decision** | what the coordinator settles during a run, with `mg decide`. The pull request shows it | - |
| **role guide** | how one role works: its skill. Not how a map looks | rules, instructions |
| **settings** | what holds for one computer: `local.settings.json` | config |

For a role, feedback ranks first, then the style guide, then the role guide. Findings and handoffs tell it what to look at.

## Who

| term | what it means | replaces |
|---|---|---|
| **editor** | Akaden or Spalose: decides on the style, gives feedback, approves maps | owner, person, people |
| **coordinator** | the agent that starts runs, answers their stops and opens the pull requests | orchestrator, runner |
| **role** | one of five jobs: surveyor, cartographer, decorator, reviewer, zone reviewer | agent, for the job |
| **session** | one Claude conversation that does a role's work in a run | agent, launch |
| **sandbox** | the folder a session works in, with only what its role may see | - |

## The work

| term | what it means | replaces |
|---|---|---|
| **mapgen** | everything from the game's data to a map's pull request. Its command is `mg` | the pipeline |
| **run** | one map going through all phases, from setup to debrief | - |
| **zone run** | the runs of all maps of a zone, then the zone review | - |
| **regeneration ticket** | a GitHub issue that says a finished map's files or feedback, or its original, changed on master, so that it needs to be generated again (SPEC 48). `mg q regen` opens one by hand, also for a map that was never drawn. One for each map. `mg q` lists them. Its **kind of work** is `compose-only`, `review-loop` or `full-regeneration` | queue entry, queue issue |
| **claim** | a coordinator takes a regeneration ticket, so that nobody else runs that map for it. `release` gives it back | assign |
| **phase** | a part of a run: setup, surveyor, cartographer, decorator, reviewer, debrief | stage |
| **setup** | only the first phase: mapgen reads the game's data. No session works in it | - |
| **step** | one thing mg does itself inside a phase, such as compose or the floor step | stage |
| **round** | one visit of a role in a run. r0 is the first one, for a drawing the initial render; r3 means it was sent back a third time | pass, launch |
| **review loop** | the reviews of one map and the fixes between them, at most 8 reviews, until nothing is left to fix | round, for the whole cycle |
| **revision** | one committed change to a map | version, round |
| **retry** | the same work again after a crash. Not a new round | try |
| **debrief** | the last phase: every session says what it did and what got in its way | - |
| **issue** | something from the debrief that got in the way. One on GitHub is always "GitHub issue" | failure |
| **role history** | what earlier sessions of a role did on this map: `history.json` | history |
| **artifacts** | the scripts and data files the roles made for themselves in a run, and the run's record, in the map's `mapgen-artifacts/`. For whoever wants them, never an input | scratch files, for the ones in git |
| **vector version** | the same shade, fade or soft edge of `map.svg` a second time as plain shapes, hidden, for the addon (SPEC 41). `mg compose-addon` makes the addon's files from it | twin, SVG version |
| **timeline** | the versions of a drawing that the watch page replays | history |
| **watch page** | the page `mg ui` opens | ui, widget, watcher |
| **slot** | room for one session on this computer (`maxAgents`) | place |
| **accept** | the coordinator lets a stopped step through, with a reason | approve |
| **approve** | an editor lets a map in, by merging its pull request | accept |
| **install** | preparing a computer for mapgen | setup |

## The map

| term | what it means | replaces |
|---|---|---|
| **zone** | an area of the game, by the game's number: 151 | area |
| **map** | one map of a zone, by the game's number: 151/1. Also its finished drawing | bundle, floor |
| **map number** | the number players see on a map's title and at exits: `visual_id` in `zone.json`, bg-wiki's where it has one. Not the game's number, which names files and commands | visual number |
| **Remapster number** | the number the addon uses for a map: `151_2` | - |
| **game map** | the map the game itself shows | original, client map |
| **alternate** | a map that shows the place of another map in another time or state, nearly the same: 82/0 of 104/0. Stored as its differences from that one, in `alternate.patch` | variant, copy |
| **original** | only the map that an alternate is made from, with files of its own | - |
| **hand-drawn map** | an earlier Remapster map, drawn by an editor. No role ever sees the one of its own map | art |
| **cut** | dividing a zone's geometry into its maps: `mg cut` | split |
| **trim** | one of the surveyor's versions of a map, with the roofs over its floor cut away: "the street trim". A map has one or several, all in `trim.json` | layer, cutaway |
| **layer** | one sheet of data of a map, generated or loaded: texturemap, heightmap, navmesh, the drawing. Inside the drawing file: a drawing layer, such as walls or labels | - |
| **level** | a storey, by height; 0 is the lowest. Of a map's own floor: L0, L1. Of a zone: the one a whole map lies on, `level` in `zone.json` | layer, floor |
| **cell** | a square of the map's grid, such as H-8 | tile, block |
| **room** | an indoor area that the game keeps apart from the street | sub-area, interior |
| **exit** | a way out to another zone | zone line |
| **passage** | the way a player walks to another map of the same zone | link, crossing, connection |
| **covered way** | a tunnel or passage on one map that the game map does not show openly | hidden passage, trail |
| **link** | only the button on the finished map that opens another map, of the same zone or not | - |
| **place** | a named place on the map, with coordinates | - |
| **drop** | a height difference people cannot walk up | cliff, climb |
| **ledge** | the line drawn at a drop | edge |
| **barrier** | a rock face or thin wall that the floor data runs across, as setup lists it in `barriers.geojson`. Data, not a drawn line | obstacle |
| **unseen wall** | a wall that stops people in the game with nothing drawn along it, as setup lists it in `stops.geojson` | invisible wall |
| **reachable floor** | the part of the walkable floor that people get to from the exits, as setup lists it in `reachable.geojson`. The rest is **out of reach**, or **doubtful** where the data cannot tell | playable area |
| **landmark** | a thing people find their way by, such as a fountain; the decorator draws it | ornament, for a thing |
| **ornament** | only the decoration of the finished map, such as the title banner, the nation's banner and the compass | - |
| **paper sheet** | Spalose's old paper, laid over every finished map. In `map.svg` it is the drawing layer `texture`. Roles see flat paper instead | parchment |
| **theme** | the look of the maps of some zones, all their colours changed: [S], Abyssea, Dynamis, Escha, Walk of Echoes. Not the type | style, filter |
| **stale** | made from data, feedback or a drawing that has changed since: `mg stale` | outdated |

Positions on a map are in **px** of the 2048 by 2048 map, sizes and heights in the world in **yalms**. The surveyor and some data files use **map units**, 512 to a side: 4 px each.

In `trim.json` an operation may be called `cut` or `drop`. Those are names of operations, not these terms: say "a `cut` operation".
