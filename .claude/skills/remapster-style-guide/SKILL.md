---
name: remapster-style-guide
description: The style guide of the Remapster maps - how walls, floor, rooms, exits, water, landmarks, labels and shading look on a City, World, Dungeon or Battlefield map. Use when you draw, review or change a map, when you need to know whether something on a map looks right, or when an editor makes or changes a rule about how maps look.
---

# Style guide

How a finished map looks. How a role works, its tools and its files are in its role guide.

A role finds the files for its map in its sandbox, in `style-guide/`.

## What to read

Read `common.md`, then the file of the map's type. That file holds only what differs from the common guide or adds to it; where the two differ, the type's file counts.

| type | what it is | read |
|---|---|---|
| City | towns; also ships and airships, if one is ever drawn | `common.md`, `city.md` |
| World | open areas under the sky; also Abyssea, Escha and Reisenjima | `common.md`, `world.md` |
| Dungeon | closed areas: caves, towers, ruins; also beastmen forts in the open | `common.md`, `dungeon.md` |
| Battlefield | active content: a single arena, or an event such as Dynamis, Odyssey, Assault or a [U] zone | `common.md`, `battlefield.md`, and the file it names there |

## How a map's type is known

`zones/<zone>/zone.json` gives the zone's `type`: `city`, `world`, `dungeon` or `battlefield`. A map with a `type` of its own, such as an arena in a dungeon, goes by that one. A battlefield also has a `look`: the type whose look it takes (`look`: proposed, 2026-12-22).

An editor can change both, with `./mg zones 85 --type dungeon` or `./mg zones 71/2 --type battlefield --look dungeon`; `--wade on` or `off` says whether its water can be walked through. A change shows once the map is drawn again from the start. Where the type is missing, mapgen takes `dungeon` and says so; the map is drawn all the same.

## Which rule goes first

1. A remark on this map.
2. The style guide.
3. The role guide.

A remark holds for its own map. It becomes a rule here only when an editor says so.

## Who changes the guide

The editors, Akaden and Spalose, decide the rules. What stands behind a rule says where it comes from:

- **a name and a date**: that editor decided it. The wording is the guide's.
- **`(proposed, <date>)`**: nobody has decided it yet. It is new, or it settles a contradiction between older rules. It counts until an editor changes or confirms it; once confirmed it gets the editor's name and the date.
- **nothing**: how the maps have been drawn so far.

All three count the same while you draw or review.

Each rule stands in one place: in `common.md` if it holds everywhere, else in the file of its type. Colours, widths and sizes are in `assets/style/tokens.json`; the guide names the class, and gives a number only where a role needs it.
